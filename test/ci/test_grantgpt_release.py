"""Check the production folder consumed by Anthropic's directory."""

import json
from pathlib import Path
import unittest


BUNDLE = Path(__file__).resolve().parents[2] / "plugins/grantgpt"


class GrantGPTReleaseTest(unittest.TestCase):
    def test_installable_files(self):
        skills = list(BUNDLE.glob("skills/*/SKILL.md"))
        self.assertTrue(skills, "The public bundle needs an installable skill")
        for path in [BUNDLE / "README.md", BUNDLE / "LICENSE", BUNDLE / ".claude-plugin/icon.png", *skills]:
            with self.subTest(file=path.name):
                self.assertFalse(path.is_symlink())
                self.assertGreater(path.stat().st_size, 0)

    def test_production_identity_and_connector(self):
        manifest = json.loads((BUNDLE / ".claude-plugin/plugin.json").read_bytes())
        self.assertEqual(manifest["name"], "grantgpt")
        self.assertTrue(manifest["version"])
        self.assertEqual(json.loads((BUNDLE / ".mcp.json").read_bytes()), {
            "mcpServers": {"grantexec": {"type": "http", "url": "https://platform.grantexec.com/grantgpt"}}
        })
