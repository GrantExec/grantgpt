"""Exercise the publisher build using a disposable copy of the real plugin."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[2]
MEMBERS = ("plugin.json", "mcp.json", "skills/grantgpt/SKILL.md", "assets/grantexec-icon.png")


class GrantGPTPackageTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.source = self.root / "plugins/grantgpt"
        self.chatgpt = self.root / "plugins/chatgpt"
        shutil.copytree(ROOT / "plugins", self.root / "plugins")
        self.builder = self.root / "bin/package-grantgpt"
        self.builder.parent.mkdir()
        shutil.copy2(ROOT / "bin/package-grantgpt", self.builder)
        version = json.loads((self.chatgpt / "plugin.json").read_bytes())["version"]
        self.archive = self.root / "tmp" / f"grantgpt-{version}.zip"

    def build(self, *args):
        return subprocess.run([self.builder, *args], cwd=self.root, text=True, capture_output=True)

    def publisher_source(self, name):
        if name == "assets/grantexec-icon.png":
            return self.source / ".claude-plugin/icon.png"
        return (self.chatgpt if name.endswith(".json") else self.source) / name

    def successful_build(self):
        result = self.build()
        self.assertEqual(result.returncode, 0, result.stderr)
        return self.archive.read_bytes()

    def test_claude_manifests_share_the_chatgpt_release_version(self):
        expected = json.loads((self.chatgpt / "plugin.json").read_bytes())["version"]
        for plugin in ("grantgpt", "claude-staging"):
            with self.subTest(plugin=plugin):
                manifest = self.root / "plugins" / plugin / ".claude-plugin/plugin.json"
                self.assertEqual(json.loads(manifest.read_bytes())["version"], expected)

    def test_packages_only_release_files_and_rebuilds_identically(self):
        (self.source / "review-notes.txt").write_text("Internal review notes")
        original = self.successful_build()
        with ZipFile(self.archive) as archive:
            self.assertCountEqual(archive.namelist(), MEMBERS)
            for name in MEMBERS:
                with self.subTest(member=name):
                    source = self.publisher_source(name).read_bytes()
                    packaged = archive.read(name)
                    if name.endswith(".json"):
                        self.assertEqual(json.loads(packaged), json.loads(source))
                    else:
                        self.assertEqual(packaged, source)

        for name in MEMBERS:
            os.utime(self.publisher_source(name), (1_000_000_000, 1_000_000_000))
        self.assertEqual(self.successful_build(), original)

    def test_browser_qa_binds_the_registered_app_and_preserves_release_content(self):
        original = self.successful_build()
        result = self.build("--browser-qa-app", "plugin_asdk_app_abc123")
        self.assertEqual(result.returncode, 0, result.stderr)
        qa_path = Path(result.stdout.strip())
        self.assertTrue(qa_path.name.endswith("-browser-qa.zip"))
        self.assertEqual(self.archive.read_bytes(), original)
        with ZipFile(qa_path) as qa, ZipFile(self.archive) as release:
            self.assertCountEqual(qa.namelist(), set(MEMBERS) - {"mcp.json"} | {".app.json"})
            manifest = json.loads(qa.read("plugin.json"))
            details = manifest["extensions"]["com.openai"]
            mapping = json.loads(qa.read(details["apps"].removeprefix("./")))
            self.assertEqual(mapping["apps"], {"grantexec": {"id": "asdk_app_abc123", "required": True}})
            self.assertNotIn("review", details)
            published = json.loads(release.read("plugin.json"))
            self.assertEqual(manifest["version"], published["version"])
            qa_interface = details["interface"].copy()
            qa_interface["displayName"] = published["extensions"]["com.openai"]["interface"]["displayName"]
            self.assertEqual(qa_interface, published["extensions"]["com.openai"]["interface"])
            for path in ("skills/grantgpt/SKILL.md", "assets/grantexec-icon.png"):
                self.assertEqual(qa.read(path), release.read(path))

    def test_guest_archive_can_coexist_with_the_connected_archive(self):
        manifests = []
        for option in ("--browser-qa-app", "--guest-qa-app"):
            result = self.build(option, "asdk_app_abc123")
            self.assertEqual(result.returncode, 0, result.stderr)
            with ZipFile(result.stdout.strip()) as archive:
                manifests.append(json.loads(archive.read("plugin.json")))
        names = [manifest["extensions"]["com.openai"]["interface"]["displayName"] for manifest in manifests]
        self.assertEqual(names, ["GrantGPT® Staging", "GrantGPT® Staging (Guest)"])
        self.assertNotEqual(manifests[0]["name"], manifests[1]["name"])
        self.assertEqual(manifests[0]["version"], manifests[1]["version"])

    def test_claude_staging_packages_the_shared_skill_and_only_the_staging_connector(self):
        result = self.build("--claude-staging")
        self.assertEqual(result.returncode, 0, result.stderr)
        skill = "skills/grantgpt/SKILL.md"
        with ZipFile(Path(result.stdout.strip())) as archive:
            self.assertCountEqual(archive.namelist(), [".claude-plugin/plugin.json", ".mcp.json", skill])
            self.assertEqual(archive.read(skill), (self.source / skill).read_bytes())
            self.assertEqual(json.loads(archive.read(".claude-plugin/plugin.json"))["name"], "grantgpt-staging")
            self.assertEqual(json.loads(archive.read(".mcp.json")), {
                "mcpServers": {"grantexec-staging": {"type": "http", "url": "https://staging.grantexec.com/grantgpt"}}
            })

    def test_browser_qa_rejects_a_listing_id_in_place_of_a_hosted_app(self):
        result = self.build("--browser-qa-app", "Plugin_abc123")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((self.root / "tmp").exists())

    def test_claude_archive_matches_the_directory_submission(self):
        result = self.build("--claude")
        self.assertEqual(result.returncode, 0, result.stderr)
        members = {".claude-plugin/plugin.json", ".mcp.json", "README.md", "LICENSE",
                   ".claude-plugin/icon.png", "skills/grantgpt/SKILL.md"}
        self.assertEqual({p.relative_to(self.source).as_posix() for p in self.source.rglob("*") if p.is_file()}, members)
        with ZipFile(Path(result.stdout.strip())) as archive:
            self.assertCountEqual(archive.namelist(), members)
            for name in members:
                self.assertEqual(archive.read(name), (self.source / name).read_bytes())
            manifest = json.loads(archive.read(".claude-plugin/plugin.json"))
            self.assertEqual(manifest["name"], "grantgpt")
            self.assertEqual(manifest["author"]["name"], "GrantExec")
            self.assertEqual(json.loads(archive.read(".mcp.json")), {
                "mcpServers": {"grantexec": {"type": "http", "url": "https://platform.grantexec.com/grantgpt"}}
            })

    def test_rejects_a_subtitle_over_the_publisher_limit(self):
        path = self.chatgpt / "plugin.json"
        manifest = json.loads(path.read_bytes())
        manifest["extensions"]["com.openai"]["interface"]["shortDescription"] = "x" * 31
        path.write_text(json.dumps(manifest))
        result = self.build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("subtitle must be 30 characters or fewer", result.stderr)

    def test_invalid_endpoint_preserves_the_last_good_archive(self):
        original = self.successful_build()
        path = self.chatgpt / "mcp.json"
        config = json.loads(path.read_bytes())
        config["mcpServers"]["grantexec"]["url"] = "https://example.invalid/grantgpt"
        path.write_text(json.dumps(config))

        result = self.build()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("production GrantGPT endpoint", result.stderr)
        self.assertEqual(self.archive.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
