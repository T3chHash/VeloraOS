import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


class TestVeloraRepoIntegrity(unittest.TestCase):
    def test_required_directories_exist(self):
        for dirname in ("branding", "config", "docs", "packages", "scripts", "themes", "dist"):
            self.assertTrue((ROOT / dirname).is_dir(), f"Missing directory: {dirname}")

    def test_required_docs_exist(self):
        for doc in (
            "README.md",
            "CONTRIBUTING.md",
            "CHANGELOG.md",
            "ROADMAP.md",
            "SECURITY.md",
            "CODE_OF_CONDUCT.md",
            "SUPPORT.md",
            "THIRD_PARTY_NOTICES.md",
        ):
            self.assertTrue((ROOT / doc).is_file(), f"Missing doc: {doc}")

    def test_theme_metadata_json_valid(self):
        json_files = list((ROOT / "themes").rglob("*.json"))
        self.assertGreaterEqual(len(json_files), 3)
        for path in json_files:
            with path.open(encoding="utf-8") as fh:
                data = json.load(fh)
            self.assertIsInstance(data, dict)

    def test_branding_svg_assets_exist(self):
        for svg in (
            "branding/velora-logo.svg",
            "branding/velora-wordmark.svg",
            "branding/velora-wallpaper-light.svg",
            "branding/velora-wallpaper-dark.svg",
        ):
            self.assertTrue((ROOT / svg).is_file(), f"Missing branding asset: {svg}")


if __name__ == "__main__":
    unittest.main()
