import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from PIL import Image

from import_sprites import import_archive, safe_archive_path


class SpriteImporterTests(unittest.TestCase):
    def test_splits_horizontal_strip_in_order(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            sheet = Image.new("RGBA", (300, 100), (0, 0, 0, 0))
            colours = [(255, 0, 0, 255), (0, 255, 0, 255), (0, 0, 255, 255)]
            for index, colour in enumerate(colours):
                for x in range(index * 100, (index + 1) * 100):
                    for y in range(100):
                        sheet.putpixel((x, y), colour)
            source = root / "sheet.png"
            sheet.save(source)
            archive_path = root / "source.zip"
            with zipfile.ZipFile(archive_path, "w") as archive:
                archive.write(source, "sheet.png")
            config_path = root / "config.json"
            config_path.write_text(json.dumps({"sheets": [{
                "asset_id": "test_sprite",
                "animation": "idle",
                "archive_path": "sheet.png",
                "frame_width": 100,
                "frame_height": 100,
                "columns": 3,
                "rows": 1
            }]}), encoding="utf-8")

            report = import_archive(archive_path, config_path, root / "out")
            self.assertEqual(report["sheets"][0]["frame_count"], 3)
            frame = Image.open(root / "out/test_sprite/idle/0001.png")
            self.assertEqual(frame.getpixel((50, 50)), colours[1])
            engine_sheet = Image.open(root / "out/test_sprite/idle/sheet.png")
            self.assertEqual(engine_sheet.size, (300, 100))
            self.assertEqual(engine_sheet.getpixel((150, 50)), colours[1])

    def test_normalizes_frames_around_configured_anchor(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            sheet = Image.new("RGBA", (200, 100), (0, 0, 0, 0))
            sheet.putpixel((50, 80), (255, 0, 0, 255))
            sheet.putpixel((150, 80), (0, 255, 0, 255))
            source = root / "sheet.png"
            sheet.save(source)
            archive_path = root / "source.zip"
            with zipfile.ZipFile(archive_path, "w") as archive:
                archive.write(source, "sheet.png")
            config_path = root / "config.json"
            config_path.write_text(json.dumps({"sheets": [{
                "asset_id": "test_sprite",
                "animation": "idle",
                "archive_path": "sheet.png",
                "frame_width": 100,
                "frame_height": 100,
                "columns": 2,
                "rows": 1,
                "normalization": {
                    "frame_width": 20,
                    "frame_height": 20,
                    "source_anchor_x": 50,
                    "source_anchor_y": 80,
                    "anchor_x": 10,
                    "anchor_y": 18
                },
                "fps": 15
            }]}), encoding="utf-8")

            report = import_archive(archive_path, config_path, root / "out")
            engine_sheet = Image.open(root / "out/test_sprite/idle/sheet.png")
            self.assertEqual(engine_sheet.size, (40, 20))
            self.assertEqual(engine_sheet.getpixel((10, 18)), (255, 0, 0, 255))
            self.assertEqual(engine_sheet.getpixel((30, 18)), (0, 255, 0, 255))
            self.assertEqual(report["sheets"][0]["engine_frame_dimensions"], [20, 20])
            self.assertEqual(report["sheets"][0]["fps"], 15)
            self.assertEqual(Image.open(root / "out/test_sprite/idle/source-sheet.png").size, (200, 100))

    def test_rejects_parent_traversal(self):
        with self.assertRaises(ValueError):
            safe_archive_path("../outside.png")


if __name__ == "__main__":
    unittest.main()
