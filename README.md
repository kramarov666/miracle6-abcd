# miracle6-abcd

GitHub Actions builds Docker images for the microservices in `a/` through `e/`
when files in their directories change. Pull requests targeting `main` build
changed services without publishing. Pushes to `main` or `pipeline` build and
publish changed services to Docker Hub as
`kramarov555/abcd-project-<service>`, tagged with
the service's `VERSION` value followed by a hyphen and the first eight
characters of the commit SHA (for example, `v1.0.0-a1b2c3d4`).

Configure the repository secrets `DOCKERHUB_USERNAME` and `DOCKERHUB_TOKEN`
with Docker Hub credentials that can push to the `kramarov555` repositories.
