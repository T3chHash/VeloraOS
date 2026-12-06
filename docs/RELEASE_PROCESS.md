# VeloraOS Release Process

## Versioning

VeloraOS follows semantic versioning (`MAJOR.MINOR.PATCH`), currently at `0.1.0`.

## Release Checklist

1. Build the ISO via `.\scripts\build-iso.ps1`.
2. Verify `dist/SHA256SUMS` and `dist/package-manifest.txt` are updated.
3. Run the QEMU UEFI live + installed verification suite (`.\scripts\vm-test.ps1`) and update `docs/test-report.md` and `docs/known-limitations.md`.
4. Update `CHANGELOG.md` with verified changes.
5. Tag the release in Git (`git tag -a v0.1.0 -m "VeloraOS 0.1.0"`).
6. **ISO Hosting**: Because `velora-0.1.0-amd64.iso` (~4.76 GB) exceeds GitHub Releases' **2 GB per-file limit**, upload the ISO to an external host (e.g., S3/Cloudflare R2, SourceForge, or a dedicated mirror) and link the verified download URL and SHA256 checksum in the GitHub Release notes.
