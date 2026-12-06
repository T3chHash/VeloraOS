# Contributing to VeloraOS

Thank you for your interest in contributing to **VeloraOS**!

## How to Contribute

1. **Fork the repository** and create a new branch from `main` for your feature or fix.
2. **Keep changes focused**: Separate branding, theming, packaging, and build-script changes into clear, logical commits.
3. **Test your changes**:
   - Run `.\scripts\inspect-env.ps1` and `.\scripts\build-iso.ps1` if you modify the ISO build pipeline.
   - Verify live boot and desktop behavior with `.\scripts\vm-test.ps1 -Mode live -Boot uefi -FreshDisk`.
4. **Do not commit large binaries or secrets**: Never commit `.iso` files, VM disk images (`.qcow2`, `.vhdx`, `.img`), or credentials.
5. **Open a Pull Request**: Describe what changed, why, and how you verified it.
