#!/usr/bin/env python3
"""Stage approved local animation strips into a local Shattered Pixel Dungeon checkout.

This copies generated sheet.png files only. It never reads or modifies the source ZIPs,
uploads files, or commits binaries to Git.
"""
from __future__ import annotations

import argparse
import shutil
from pathlib import Path

ALLOWED = {
    "monster_slime": {"idle", "walk", "attack1", "attack2", "block", "hurt", "jump_fall", "death"},
    "demon_a": {"idle", "walk", "attack01", "attack02", "hurt", "death"},
    "blood_monster_a": {"idle", "walk", "attack01", "attack02", "hurt", "death"},
    "human_soldier": {"idle", "walk", "attack1", "attack2", "block", "hurt", "jump_fall", "death"},
}


def stage(import_dir: Path, game_root: Path, dry_run: bool = False) -> list[tuple[Path, Path]]:
    import_dir = import_dir.resolve()
    game_root = game_root.resolve()
    assets_root = (game_root / "core" / "src" / "main" / "assets" / "sprites" / "system").resolve()
    if not (game_root / "core" / "src" / "main").is_dir():
        raise FileNotFoundError(f"Not a Shattered Pixel Dungeon checkout: {game_root}")

    copied: list[tuple[Path, Path]] = []
    for asset_id, animations in ALLOWED.items():
        for animation in sorted(animations):
            source = (import_dir / asset_id / animation / "sheet.png").resolve()
            if not source.is_relative_to(import_dir):
                raise ValueError(f"Unsafe source path: {source}")
            if not source.is_file():
                raise FileNotFoundError(f"Missing imported animation sheet: {source}")
            destination = (assets_root / asset_id / f"{animation}.png").resolve()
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
        pairs = stage(args.import_dir, args.game_root, args.dry_run)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    verb = "Would stage" if args.dry_run else "Staged"
    for source, destination in pairs:
        print(f"{verb}: {source} -> {destination}")
    print(f"{verb} {len(pairs)} animation strips.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
