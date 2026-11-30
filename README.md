# Public Container Attestation Test Images 2

This public repository is the second producer for the multi-repository GitHub container attestation POC.

| Image | Logical subject name |
|---|---|
| Gateway | `ghcr.io/contosodfd/container-attestation-public-images-poc-2/public-test-gateway` |
| Processor | `ghcr.io/contosodfd/container-attestation-public-images-poc-2/public-test-processor` |
| Scheduler | `ghcr.io/contosodfd/container-attestation-public-images-poc-2/public-test-scheduler` |

The workflow builds local Linux amd64 OCI layouts. It does not push images to a registry. It creates and verifies GitHub-hosted provenance for each OCI manifest SHA-256 value and uploads the evidence as one workflow artifact.

Required workflow permissions:

```yaml
contents: read
id-token: write
attestations: write
```

## References

- [GitHub artifact attestations](https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations)
- [`actions/attest`](https://github.com/actions/attest)
- [`gh attestation verify`](https://cli.github.com/manual/gh_attestation_verify)
