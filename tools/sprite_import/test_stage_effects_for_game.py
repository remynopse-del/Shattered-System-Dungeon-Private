import tempfile
import unittest
from pathlib import Path

from stage_effects_for_game import stage_effects


class StageEffectsTests(unittest.TestCase):
    EFFECTS = [
        "attack_claw_001",
        "attack_slash_001",
        "spell_attack_up_001",
        "spell_haste_001",
        "spell_heal_001",
        "spell_poison_001",
        "lightning_burst_001",
    ]

    def prepare(self, root):
        imported = root / "imported"
        game = root / "game"
        (game / "core/src/main").mkdir(parents=True)
        for asset_id in self.EFFECTS:
            source = imported / asset_id / "default" / "sheet.png"
            source.parent.mkdir(parents=True, exist_ok=True)
            source.write_bytes(b"effect-test")
        return imported, game

    def test_stages_only_allowlisted_free_effects(self):
        with tempfile.TemporaryDirectory() as directory:
            imported, game = self.prepare(Path(directory))
            copied = stage_effects(imported, game)
            self.assertEqual(len(copied), 7)
            self.assertTrue((game / "core/src/main/assets/effects/system/spell_heal_001.png").is_file())
            self.assertFalse((game / "core/src/main/assets/effects/system/paid_only.png").exists())

    def test_dry_run_does_not_copy(self):
        with tempfile.TemporaryDirectory() as directory:
            imported, game = self.prepare(Path(directory))
            copied = stage_effects(imported, game, dry_run=True)
            self.assertEqual(len(copied), 7)
            self.assertFalse((game / "core/src/main/assets/effects/system").exists())


if __name__ == "__main__":
    unittest.main()
