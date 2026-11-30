"""Repository integrity checks for the Prop Hunt X addon."""

from pathlib import Path
import json
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
GAMEMODES = ROOT / "gamemodes"
PROPHUNT = GAMEMODES / "prop_hunt"


class ProjectIntegrityTests(unittest.TestCase):
    def test_required_gamemode_entrypoints_exist(self):
        for path in (
            PROPHUNT / "prop_hunt.txt",
            PROPHUNT / "gamemode" / "init.lua",
            PROPHUNT / "gamemode" / "cl_init.lua",
            PROPHUNT / "gamemode" / "sh_init.lua",
            GAMEMODES / "fretta" / "gamemode" / "init.lua",
        ):
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertTrue(path.is_file(), f"Missing project entrypoint: {path}")
                self.assertGreater(path.stat().st_size, 0, f"Empty project entrypoint: {path}")

    def test_gamemode_metadata_names_match_folder(self):
        metadata = (PROPHUNT / "prop_hunt.txt").read_text(encoding="utf-8")
        self.assertRegex(metadata, r'"prop_hunt"\s*\{')
        self.assertRegex(metadata, r'"title"\s*"Prop Hunt: X2Z"')
        self.assertRegex(metadata, r'"workshopid"\s*"\d+"')

    def test_project_contains_all_expected_source_groups(self):
        lua_files = list(ROOT.rglob("*.lua"))
        self.assertGreaterEqual(len(lua_files), 100, "Unexpectedly few Lua files; project may be incomplete")
        empty_lua = [str(path.relative_to(ROOT)) for path in lua_files if path.stat().st_size == 0]
        self.assertEqual([], empty_lua, "Empty Lua source files:\n" + "\n".join(empty_lua))
        self.assertGreater(len(list(PROPHUNT.rglob("*.vmt"))), 0, "No material definitions found")
        self.assertGreater(len(list(PROPHUNT.rglob("*.vtf"))), 0, "No material textures found")
        self.assertGreater(len(list(PROPHUNT.rglob("*.mdl"))), 0, "No model assets found")
        self.assertGreater(len(list((PROPHUNT / "gamemode" / "langs").glob("*.lua"))), 0)
        self.assertGreater(len(list((ROOT / "templates" / "lua").rglob("*.lua"))), 0)

    def test_server_configuration_and_update_manifest_are_complete(self):
        for path in (ROOT / "cfg" / "server.cfg", ROOT / "cfg" / "listenserver.cfg",
                     ROOT / "README.MD", ROOT / "CHANGES.MD"):
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertTrue(path.is_file(), f"Missing project file: {path}")
                self.assertGreater(path.stat().st_size, 0, f"Empty project file: {path}")

        manifest = json.loads((ROOT / "updates" / "update.json").read_text(encoding="utf-8"))
        for key in ("version", "revision", "url", "notice"):
            with self.subTest(manifest_key=key):
                self.assertTrue(manifest.get(key), f"Missing update manifest field: {key}")

    def test_material_texture_references_resolve_inside_project(self):
        content_root = PROPHUNT / "content"
        texture_root = content_root / "materials"
        self.assertTrue(texture_root.is_dir(), "Missing content/materials directory")
        available_textures = {
            path.relative_to(texture_root).as_posix().casefold()
            for path in texture_root.rglob("*.vtf")
        }
        missing = []
        for material in texture_root.rglob("*.vmt"):
            source = material.read_text(encoding="utf-8", errors="replace")
            for texture in re.findall(r'"\$(?:basetexture|bumpmap|normalmap|detail)"\s*"([^"]+)"', source, re.I):
                texture_path = (texture.replace("\\", "/") + ".vtf").lstrip("/").casefold()
                if texture_path not in available_textures:
                    missing.append(f"{material.relative_to(ROOT)} -> {texture}")
        self.assertEqual([], missing, "Unresolved VMT texture references:\n" + "\n".join(missing))

    def test_server_smoke_test_is_included(self):
        harness = ROOT / "tests" / "gmod" / "autorun" / "server" / "prophuntx_qa.lua"
        workflow = ROOT / ".github" / "workflows" / "qa.yml"
        self.assertTrue(harness.is_file(), "Missing in-game server smoke test")
        self.assertTrue(workflow.is_file(), "Missing GitHub Actions QA workflow")


if __name__ == "__main__":
    unittest.main(verbosity=2)
