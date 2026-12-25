#!/usr/bin/env python3
"""Extract explicitly configured sprite-sheet cells from a ZIP without modifying it.

Requires Pillow: python -m pip install Pillow
The source archive is read in place; only extracted frame PNGs and a report are written.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import zipfile
from io import BytesIO
from pathlib import Path, PurePosixPath
from typing import Any

try:
    from PIL import Image
except ImportError as exc:
    raise SystemExit("Pillow is required. Install it with: python -m pip install Pillow") from exc


def safe_archive_path(value: str) -> str:
    path = PurePosixPath(value)
    if path.is_absolute() or ".." in path.parts or not path.parts:
        raise ValueError(f"Unsafe archive path: {value!r}")
    return str(path)


def safe_output_component(value: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,79}", value):
        raise ValueError(f"Unsafe output name: {value!r}")
    return value


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def import_archive(archive_path: Path, config_path: Path, output_dir: Path) -> dict[str, Any]:
    config = json.loads(config_path.read_text(encoding="utf-8"))
    sheets = config.get("sheets")
    if not isinstance(sheets, list) or not sheets:
        raise ValueError("Config must contain a non-empty 'sheets' array")

    report: dict[str, Any] = {
        "schema_version": 1,
        "archive_name": archive_path.name,
        "archive_sha256": sha256(archive_path.read_bytes()),
        "sheets": [],
    }
    output_dir.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(archive_path) as archive:
        archive_names = set(archive.namelist())
        for entry in sheets:
            asset_id = safe_output_component(entry["asset_id"])
            animation = safe_output_component(entry["animation"])
            source = safe_archive_path(entry["archive_path"])
            fw, fh = int(entry["frame_width"]), int(entry["frame_height"])
            if fw <= 0 or fh <= 0:
                raise ValueError(f"Invalid frame size for {asset_id}/{animation}")
            if source not in archive_names:
                raise FileNotFoundError(f"Archive entry not found: {source}")

            raw = archive.read(source)
            image = Image.open(BytesIO(raw)).convert("RGBA")
            width, height = image.size
            if width % fw or height % fh:
                raise ValueError(
                    f"{source} is {width}x{height}, not divisible by configured "
                    f"frame size {fw}x{fh}"
                )
            columns, rows = width // fw, height // fh
            expected_columns = entry.get("columns")
            expected_rows = entry.get("rows")
            if expected_columns is not None and int(expected_columns) != columns:
                raise ValueError(f"{source}: expected {expected_columns} columns, found {columns}")
            if expected_rows is not None and int(expected_rows) != rows:
                raise ValueError(f"{source}: expected {expected_rows} rows, found {rows}")

            fps = entry.get("fps")
            if fps is not None and int(fps) <= 0:
                raise ValueError(f"FPS must be positive for {asset_id}/{animation}")

            normalization = entry.get("normalization")
            if normalization:
                nfw = int(normalization["frame_width"])
                nfh = int(normalization["frame_height"])
                source_anchor_x = int(normalization["source_anchor_x"])
                source_anchor_y = int(normalization["source_anchor_y"])
                anchor_x = int(normalization["anchor_x"])
                anchor_y = int(normalization["anchor_y"])
                if nfw <= 0 or nfh <= 0:
                    raise ValueError(f"Invalid normalized frame size for {asset_id}/{animation}")
                if not (0 <= anchor_x < nfw and 0 <= anchor_y < nfh):
                    raise ValueError(f"Normalized anchor is outside the output frame for {asset_id}/{animation}")
                if not (0 <= source_anchor_x < fw and 0 <= source_anchor_y < fh):
                    raise ValueError(f"Source anchor is outside the source frame for {asset_id}/{animation}")
            else:
                nfw, nfh = fw, fh
                source_anchor_x = source_anchor_y = anchor_x = anchor_y = None

            frame_count = 0
            target = output_dir / asset_id / animation
            target.mkdir(parents=True, exist_ok=True)
            # Preserve the source strip for audit; sheet.png is the engine-ready strip.
            image.save(target / "source-sheet.png", optimize=True)
            engine_image = Image.new("RGBA", (columns * nfw, rows * nfh), (0, 0, 0, 0))
            for row in range(rows):
                for column in range(columns):
                    source_frame = image.crop(
                        (column * fw, row * fh, (column + 1) * fw, (row + 1) * fh)
                    )
                    if normalization:
                        frame = Image.new("RGBA", (nfw, nfh), (0, 0, 0, 0))
                        frame.alpha_composite(
                            source_frame,
                            (anchor_x - source_anchor_x, anchor_y - source_anchor_y),
                        )
                    else:
                        frame = source_frame
                    engine_image.alpha_composite(frame, (column * nfw, row * nfh))
                    frame.save(target / f"{frame_count:04d}.png", optimize=True)
                    frame_count += 1
            engine_image.save(target / "sheet.png", optimize=True)

            report["sheets"].append({
                "asset_id": asset_id,
                "animation": animation,
                "archive_path": source,
                "source_sha256": sha256(raw),
                "source_dimensions": [width, height],
                "frame_dimensions": [fw, fh],
                "engine_frame_dimensions": [nfw, nfh],
                "engine_anchor": ([anchor_x, anchor_y] if normalization else None),
                "fps": (int(fps) if fps is not None else None),
                "columns": columns,
                "rows": rows,
                "frame_count": frame_count,
                "order": "row-major, left-to-right then top-to-bottom",
                "output_directory": str(Path(asset_id) / animation),
                "engine_sheet": str(Path(asset_id) / animation / "sheet.png"),
            })

    (output_dir / "import-report.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="Original ZIP archive (read-only)")
    parser.add_argument("config", type=Path, help="JSON file with explicit sheet geometry")
    parser.add_argument("output", type=Path, help="Directory for extracted PNG frames")
    args = parser.parse_args()
    try:
        report = import_archive(args.archive, args.config, args.output)
    except (KeyError, TypeError, ValueError, OSError, zipfile.BadZipFile) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    total = sum(item["frame_count"] for item in report["sheets"])
    print(f"Imported {len(report['sheets'])} sheets / {total} frames to {args.output}")
    print(f"Report: {args.output / 'import-report.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
