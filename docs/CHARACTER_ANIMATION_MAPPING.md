# Character animation mapping

This milestone adds `character_sheets.config.json`, an explicit import configuration for the named animation strips in the two character archives.

## Imported animation strips

| Character | Frame size | Animations |
|---|---:|---|
| Human Soldier Sword & Shield | 96×96 | attack1 (8), attack2 (8), block (6), death (10), hurt (4), idle (6), jump_fall (6), walk (8) |
| Monster Slime | 96×96 | attack1 (8), attack2 (8), block (6), death (10), hurt (4), idle (6), jump_fall (6), walk (8) |
| Demon_A | 100×100 | attack01 (7), attack02 (7), death (4), hurt (4), idle (6), walk (8) |
| Blood Monster_A | 100×100 | attack01 (8), attack02 (8), death (4), hurt (4), idle (6), walk (8) |

All entries use the no-shadow source variants. The game renderer should own the shadow layer.

## Direction handling

The multi-row overview sheets are deliberately not included in the importer config yet. Their row/column semantics have not been authoritatively established. Do not label their rows as north/east/south/west or diagonals based only on dimensions or a tiny contact sheet.

The dedicated animation strips are imported as named animations with row-major frame order. Directional support remains unresolved until the original sheet documentation or a sufficiently clear visual inspection confirms the mapping.

## Validation

The configuration's 28 source paths were checked against the original ZIP members. Every image exists, dimensions divide evenly by its declared 96×96 or 100×100 frame size, and the resulting frame counts match the declared columns. This validates archive paths and geometry; it does not yet run the repository importer or prove in-game playback.

## Licensing boundary

The source ZIPs and extracted image files remain local and are not committed. This config contains only source paths and metadata. Follow each pack's licence and attribution terms before bundling assets in a distributable APK.
