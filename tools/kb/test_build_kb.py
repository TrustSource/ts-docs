"""Tests for build_kb.py. Run: python3 -m unittest discover -s tools/kb"""

import json
import tempfile
import unittest
from pathlib import Path

import build_kb

PAGES = ["index.md", "v3/02-inbound/01-check.md", "shared/background/a.md", "ce/02-inbound/01-check.md",
         "ce/01-installation-setup/index.md", "assets/note.md"]


class BuildTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        docs, self.out = Path(tmp.name, "docs"), Path(tmp.name, "kb")
        for page in PAGES:
            path = docs / page
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(f"# Title of {page}\n", encoding="utf-8")
        self.count = build_kb.build(docs, self.out, build_kb.DEFAULT_BASE_URL)

    def written(self):
        return sorted(p.relative_to(self.out).as_posix() for p in self.out.rglob("*.md"))

    def test_ce_and_assets_stay_out_of_the_knowledge_base(self):
        self.assertEqual(self.written(), ["index.md", "shared/background/a.md", "v3/02-inbound/01-check.md"])
        self.assertEqual(self.count, 3)
        self.assertFalse((self.out / "ce").exists())

    def test_sidecar_carries_url_edition_and_title(self):
        meta = json.loads((self.out / "v3/02-inbound/01-check.md.metadata.json").read_text(encoding="utf-8"))
        self.assertEqual(meta["metadataAttributes"], {
            "url": "https://help.trustsource.io/v3/02-inbound/01-check/",
            "edition": "v3",
            "title": "Title of v3/02-inbound/01-check.md",
            "source": "ts-docs",
        })


if __name__ == "__main__":
    unittest.main()
