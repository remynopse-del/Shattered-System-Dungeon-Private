# Sprite import tooling

The configured importer reads sprite sheets from the original ZIP archives and exports both individual transparent PNG frames and an engine-ready copy of each full animation strip. It does not modify or re-pack the original archive.

## Requirements

- Python 3.10+
- Pillow (install with `python -m pip install -r requirements.txt`)

## Usage

```bash
python import_sprites.py /path/to/source-pack.zip config.json /path/to/output
```

Start from `config.example.json`. Every sheet entry must explicitly state:

- stable `asset_id` and `animation` names
- exact `archive_path` inside the ZIP
- `frame_width` and `frame_height`
- optional expected `columns` and `rows`
- optional `fps` and per-entry `normalization` anchor settings

The tool validates that image dimensions divide evenly by the configured cell size and checks optional row/column expectations. Optional per-entry `normalization` settings crop transparent margins into a fixed-size output cell while preserving a configured source anchor (usually the feet/baseline). It writes:

- `<asset_id>/<animation>/source-sheet.png` — original source strip preserved for audit.
- `<asset_id>/<animation>/sheet.png` — engine-ready animation strip. If normalization is configured, frames are cropped and aligned to the declared anchor; otherwise source geometry is preserved.
- `<asset_id>/<animation>/0000.png`, etc. — individual row-major frames for inspection and later processing.
- `import-report.json` — archive/source hashes, dimensions, frame counts, ordering, and output paths.

The engine sheet is a local build input. Do not commit it to GitHub unless the exact asset licence and repository visibility permit that use.

## Current limitations

- Does not infer animation names or map multi-row sheets to directions.
- Does not resize, trim, pad, or normalize character anchors.
- Does not determine whether an asset is licensed for use; check the manifest and source licence before importing.
- Does not write extracted third-party binaries back to GitHub.

## Safety

The importer rejects archive paths containing parent traversal and validates output folder names. Keep the source ZIPs in their original permitted storage. Only import assets whose licence and intended use have been reviewed.

## Stage into a local game checkout

After importing all four character archives, use the staging helper from this directory:

```bash
python stage_for_game.py /path/to/import-output /path/to/shattered-pixel-dungeon
```

Check the destination list first with `--dry-run`. The helper copies only the 16 animation strips currently referenced by the four prototype sprite classes into `core/src/main/assets/sprites/system/`. It does not commit or upload them. Keep the staged binary files local and follow each source pack's licence and attribution terms.

## Stage free effects into a local game checkout

After importing the selected free effect strips, run:

```bash
python stage_effects_for_game.py /path/to/effect-import-output /path/to/shattered-pixel-dungeon
```

Use `--dry-run` first. The helper copies only the seven allowlisted small-variant effect sheets into `core/src/main/assets/effects/system/`. It does not copy large variants, paid-only entries, or any standalone archive. These files remain local build inputs.
