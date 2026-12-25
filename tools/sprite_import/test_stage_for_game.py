import tempfile
import unittest
from pathlib import Path

from stage_for_game import stage


class StageForGameTests(unittest.TestCase):
    def test_stages_only_allowlisted_strips(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            imported = root / "imported"
            game = root / "game"
            (game / "core/src/main").mkdir(parents=True)
            for asset_id, animation in [
                ("monster_slime", "idle"),
                ("monster_slime", "walk"),
                ("monster_slime", "attack1"),
                ("monster_slime", "death"),
                ("demon_a", "idle"),
                ("demon_a", "walk"),
                ("demon_a", "attack01"),
                ("demon_a", "death"),
                ("blood_monster_a", "idle"),
                ("blood_monster_a", "walk"),
                ("blood_monster_a", "attack01"),
                ("blood_monster_a", "death"),
                ("human_soldier", "idle"),
                ("human_soldier", "walk"),
                ("human_soldier", "attack1"),
                ("human_soldier", "death"),
            ]:
                source = imported / asset_id / animation / "sheet.png"
                source.parent.mkdir(parents=True, exist_ok=True)
                source.write_bytes(b"test-png")
            copied = stage(imported, game)
            self.assertEqual(len(copied), 16)
            self.assertTrue((game / "core/src/main/assets/sprites/system/monster_slime/idle.png").is_file())
            self.assertFalse((game / "core/src/main/assets/sprites/system/monster_slime/attack2.png").exists())

    def test_dry_run_does_not_copy(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            imported = root / "imported"
            game = root / "game"
            (game / "core/src/main").mkdir(parents=True)
            for asset_id, animations in {
                "monster_slime": ["idle", "walk", "attack1", "death"],
                "demon_a": ["idle", "walk", "attack01", "death"],
                "blood_monster_a": ["idle", "walk", "attack01", "death"],
                "human_soldier": ["idle", "walk", "attack1", "death"],
            }.items():
                for animation in animations:
                    source = imported / asset_id / animation / "sheet.png"
                    source.parent.mkdir(parents=True, exist_ok=True)
                    source.write_bytes(b"test")
            copied = stage(imported, game, dry_run=True)
            self.assertEqual(len(copied), 16)
            self.assertFalse((game / "core/src/main/assets/sprites/system").exists())


if __name__ == "__main__":
    unittest.main()
