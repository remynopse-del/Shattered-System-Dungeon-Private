# Sprite import tooling

The configured importer splits sprite sheets stored inside ZIP archives into individual transparent PNG frames. It reads the original archive in place and never edits or re-packs it.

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

The tool validates that image dimensions divide evenly by the configured cell size and checks optional row/column expectations. Frames are exported in row-major order as zero-padded PNG filenames. An `import-report.json` records archive and source hashes, dimensions, frame counts, ordering, and output paths.

## Current limitations

- Does not infer animation names or map multi-row sheets to directions.
- Does not resize, trim, pad, or normalize character anchors.
- Does not determine whether an asset is licensed for use; check the manifest and source licence before importing.
- Does not write extracted third-party binaries back to GitHub.

## Safety

The importer rejects archive paths containing parent traversal and validates output folder names. Keep the source ZIPs in their original permitted storage. Only import assets whose licence and intended use have been reviewed.
