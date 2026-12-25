# Sprite import tooling

The importer is intentionally not implemented against guessed sheet layouts. The supplied packs contain different character canvas sizes and animation arrangements, so each sheet must first be inspected and described.

## Required importer behaviour

- Accept an explicit per-sheet configuration; do not guess columns, rows, or frame order.
- Validate that configured frame rectangles fit within the source image.
- Export frames in source order with transparency preserved.
- Support nearest-neighbour resizing and configurable transparent padding.
- Keep a consistent anchor/baseline across all animations for a character.
- Emit a report containing source hash, output dimensions, frame count, and configuration.
- Refuse assets whose manifest status is `needs-review` or `restricted`.
- Never modify or overwrite the original source file.

## First supported configuration targets

- FreeCharacters character sheets: source canvas reported as 96×96 pixels per frame.
- Tiny RPG Character sheets: source canvas reported as 100×100 pixels per frame.

These dimensions are intake notes, not proof that every sheet in a pack uses the same layout. Verify each source sheet before configuring an import.
