# Shattered System Dungeon — Private Development Workspace

Private workspace for development metadata, original project tools, approved project-owned resources, and integration documentation.

## Project boundaries

- **Game source:** [shattered-pixel-dungeon](https://github.com/remynopse-del/shattered-pixel-dungeon)
- **Gameplay rules and simulation:** [PROJECT-SYSTEM](https://github.com/remynopse-del/PROJECT-SYSTEM)
- **Private development workspace:** this repository

## Repository layout

- `docs/ASSET_PIPELINE.md` — asset licensing, intake, animation and integration rules.
- `docs/ASSET_SHEET_AUDIT.md` — inspected source-sheet dimensions and frame counts.
- `docs/CHARACTER_ANIMATION_MAPPING.md` — all 28 character animations and four master-sheet references.
- `docs/CHARACTER_ROLES_SYSTEM_GUIDE.md` — PROJECT SYSTEM-first role mapping with HWFWM as thematic inspiration.
- `assets/manifest/` — source metadata and restrictions; not a dump of source asset packs.
- `tools/sprite_import/` — configured ZIP sprite-sheet importer, complete character configuration, local staging helper, and tests.

## Asset licensing

Do not upload original third-party asset archives or extracted files unless their licence explicitly permits the storage and intended distribution. Private visibility does not override licence restrictions. Preserve exact attribution and licence records, and review all bundled assets before distributing an APK.

## Development status

The first importer implementation is in place and has passed a synthetic ZIP extraction test. The source character sheets have been audited for dimensions and frame counts. No third-party image binaries have been committed, no game source has yet been changed by this repository, and no APK has been built.
