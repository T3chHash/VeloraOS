# VeloraOS Testing Guide

## Automated CI Checks (GitHub Actions)

The `.github/workflows/ci.yml` workflow runs on every push and pull request to `main`:

- Python syntax compilation (`py_compile`) for `packages/velora-welcome/velora-welcome.py`, `scripts/generate_aurorae.py`, and `scripts/qmp-helper.py`.
- Unit tests (`unittest`) in `tests/`.
- JSON validation for `themes/**/metadata.json`.
- Repository hygiene checks (ensuring no `.iso`, `.qcow2`, `.vhdx`, or `__pycache__` files are tracked).

> **Note**: Full ISO builds (`build-iso.ps1` / `build-iso.sh`) require WSL2, `squashfs-tools`, and ~15+ GB of disk space, so they are executed locally rather than on GitHub-hosted runners.

## VM & Hardware Testing

See [docs/test-report.md](test-report.md) for the QEMU 11.1.0 UEFI verification results and [docs/HARDWARE_COMPATIBILITY.md](HARDWARE_COMPATIBILITY.md) for the physical hardware testing matrix.
