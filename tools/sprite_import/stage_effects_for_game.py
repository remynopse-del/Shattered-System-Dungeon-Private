#!/usr/bin/env python3
"""Stage the allowlisted free effect strips into a local game checkout.

Copies only the selected small-variant engine sheets. Does not upload, commit,
or repackage the source asset archive.
"""
from __future__ import annotations

import argparse
import shutil
from pathlib import Path

ALLOWED_EFFECTS = {
    "attack_claw_001",
    "attack_slash_001",
    "spell_attack_up_001",
    "spell_haste_001",
    "spell_heal_001",
    "spell_poison_001",
    "lightning_burst_001",
}


def stage_effects(import_dir: Path, game_root: Path, dry_run: bool = False):
    import_dir = import_dir.resolve()
    game_root = game_root.resolve()
    assets_root = (game_root / "core" / "src" / "main" / "assets" / "effects" / "system").resolve()
    if not (game_root / "core" / "src" / "main").is_dir():
        raise FileNotFoundError(f"Not a Shattered Pixel Dungeon checkout: {game_root}")

    copied = []
    for asset_id in sorted(ALLOWED_EFFECTS):
        source = (import_dir / asset_id / "default" / "sheet.png").resolve()
        if not source.is_relative_to(import_dir):
            raise ValueError(f"Unsafe source path: {source}")
        if not source.is_file():
            raise FileNotFoundError(f"Missing imported effect sheet: {source}")
        destination = (assets_root / f"{asset_id}.png").resolve()
        if not destination.is_relative_to(assets_root):
            raise ValueError(f"Unsafe destination path: {destination}")
        if not dry_run:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)
        copied.append((source, destination))
    return copied


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("import_dir", type=Path, help="Output directory from import_sprites.py")
    parser.add_argument("game_root", type=Path, help="Local game repository checkout")
    parser.add_argument("--dry-run", action="store_true", help="Validate paths without copying")
    args = parser.parse_args()
    try:
        pairs = stage_effects(args.import_dir, args.game_root, args.dry_run)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    verb = "Would stage" if args.dry_run else "Staged"
    for source, destination in pairs:
        print(f"{verb}: {source} -> {destination}")
    print(f"{verb} {len(pairs)} free effect strips.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
