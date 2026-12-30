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

On pushes to `pipeline` that build images, the pipeline commits updated image
tags directly to `abcd/base/overlays/stg/kustomization.yaml` in
`kramarov666/miracle6-k8s`. On pushes to `main`, it opens a pull request to
update `abcd/base/overlays/prod/kustomization.yaml`. Configure `APP_ID` and
`APP_PRIVATE_KEY` as Actions secrets in this repository. The GitHub App must be
installed on `miracle6-k8s` with repository `Contents` and `Pull requests`
permissions set to read and write.
