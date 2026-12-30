import logging
import os
import time

from kafka import KafkaConsumer, KafkaProducer

#test!
SERVICE_NAME = "b"
TOPIC = SERVICE_NAME
UPSTREAM_TOPIC = "a"
KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
UPSTREAM_TIMEOUT_SECONDS = 5 * 60


def main() -> None:
    logging.basicConfig(
        level=os.getenv("LOG_LEVEL", "INFO").upper(),
        format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    logger = logging.getLogger(SERVICE_NAME)
    logger.info("Connecting to Kafka at %s", KAFKA_BOOTSTRAP_SERVERS)
    producer = KafkaProducer(
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
        request_timeout_ms=10000,
        max_block_ms=10000,
        value_serializer=lambda value: value.encode("utf-8"),
    )
    consumer = KafkaConsumer(
        UPSTREAM_TOPIC,
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
        request_timeout_ms=30000,
        group_id=f"{SERVICE_NAME}-consumer",
        auto_offset_reset="latest",
        enable_auto_commit=True,
        value_deserializer=lambda value: value.decode("utf-8"),
    )
    logger.info(
        "Started; publishing to '%s' and watching '%s'",
        TOPIC,
        UPSTREAM_TOPIC,
    )
    last_message_at = time.monotonic()

    try:
        while True:
            records = consumer.poll(timeout_ms=1000)
            if records:
                last_message_at = time.monotonic()
                for messages in records.values():
                    for message in messages:
                        logger.info(
                            "Received %r from topic '%s'",
                            message.value,
                            UPSTREAM_TOPIC,
                        )
                        producer.send(TOPIC, value="ping")
                        producer.flush()
                        logger.info("Sent ping to topic '%s'", TOPIC)

            now = time.monotonic()
            if now - last_message_at >= UPSTREAM_TIMEOUT_SECONDS:
                raise TimeoutError(
                    f"No messages received on topic '{UPSTREAM_TOPIC}' for "
                    f"{UPSTREAM_TIMEOUT_SECONDS} seconds"
                )

    except KeyboardInterrupt:
        logger.info("Stopped")
    except TimeoutError as error:
        logger.error("ERROR: %s", error)
        raise SystemExit(1) from error
    finally:
        consumer.close()
        producer.close()


if __name__ == "__main__":
    main()
