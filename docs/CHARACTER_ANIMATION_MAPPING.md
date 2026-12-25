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


## Transparent-margin normalization

The source cells contain large transparent borders. The engine-ready sheets are now normalized around a fixed baseline anchor so the sprite dimensions and shadows fit the dungeon grid. The source ZIPs and `source-sheet.png` outputs retain the original artwork; `sheet.png` and numbered frame PNGs are the normalized engine outputs.

| Character | Source cell | Engine frame | Source anchor | Output anchor |
|---|---:|---:|---:|---:|
| Human Soldier | 96×96 | 49×34 | (48, 58) | (22, 30) |
| Slime | 96×96 | 46×26 | (48, 57) | (14, 21) |
| Demon_A | 100×100 | 52×29 | (50, 58) | (22, 25) |
| Blood Monster_A | 100×100 | 46×30 | (50, 57) | (13, 27) |

The fixed source/output anchors were calculated across all 28 dedicated animation strips. This preserves each frame's position relative to its source anchor, rather than centering each frame independently. The main multi-row overview sheets remain excluded until direction semantics are confirmed.
