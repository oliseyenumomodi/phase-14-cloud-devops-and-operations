# Image Hardening Checklist

- [ ] Small supported base image.
- [ ] Dependencies installed before source copy where caching helps.
- [ ] No package manager cache in the runtime image.
- [ ] Non-root runtime user.
- [ ] Read-only application source where practical.
- [ ] No secrets in Dockerfile, build args or image history.
- [ ] Health endpoint available.
- [ ] Version and commit labels.
- [ ] Vulnerability scan and SBOM recorded.
- [ ] Image digest retained.
