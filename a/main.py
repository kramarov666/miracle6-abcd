import logging
import os
import time

from kafka import KafkaProducer

#test comment
#test comment 2
SERVICE_NAME = "a"
TOPIC = SERVICE_NAME
KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
INTERVAL_SECONDS = 10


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
    logger.info("Started; publishing to topic '%s'", TOPIC)

    try:
        while True:
            producer.send(TOPIC, value="ping")
            producer.flush()
            logger.info("Sent ping to topic '%s'", TOPIC)
            time.sleep(INTERVAL_SECONDS)
    except KeyboardInterrupt:
        logger.info("Stopped")
    finally:
        producer.close()


if __name__ == "__main__":
    main()
