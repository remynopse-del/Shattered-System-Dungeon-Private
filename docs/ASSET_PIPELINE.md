# Asset intake and sprite pipeline

## Purpose

This repository is the private development workspace for Shattered System Dungeon. The game source remains in `remynopse-del/shattered-pixel-dungeon`; authoritative gameplay rules remain in `remynopse-del/PROJECT-SYSTEM`.

## Asset handling rules

- Do not commit the original third-party ZIP archives.
- Do not commit extracted third-party sprites or effects unless the specific asset licence clearly permits that storage and the intended distribution.
- A private repository does not change an asset licence.
- Keep source attribution, licence URL, pack version, and exact permitted-use notes with every asset entry.
- Import only files explicitly identified as free/permitted by the pack documentation. Do not infer that an asset is free from its filename.
- Never upload paid-only items, standalone asset packs, or files whose permission is unclear.
- Before shipping an APK, review every bundled asset's licence and include required attribution in the game's credits/about screen and notices.

## Planned first character set

| Character | Source pack | Intended use | Status |
|---|---|---|---|
| Human Soldier Sword & Shield | FreeCharacters Animations Asset Pack | Guard, mercenary, adventurer or ally NPC prototype | All 8 animation strips configured |
| Monster Slime | FreeCharacters Animations Asset Pack | Early-floor ooze / ecosystem creature | All 8 animation strips configured |
| Demon_A | Tiny RPG Character Asset Pack 02 | Demon-type hostile archetype; intelligence/faction status unresolved | All 6 animation strips configured |
| Blood Monster_A | Tiny RPG Character Asset Pack 02 | Blood-affinity predator archetype; powers unresolved | All 6 animation strips configured |

The source packs remain in the user's original email/local storage. No third-party source images are committed to this repository.

## Animation import requirements

1. Inspect the source sheet and its documentation before slicing.
2. Preserve frame order and each animation's frame count.
3. Use nearest-neighbour scaling only; never blur pixel-art edges.
4. Keep a consistent feet/baseline anchor across idle, walk, attack, hurt, and death states.
5. Use transparent padding rather than stretching artwork to fill a cell.
6. Prefer no-shadow character variants when the game renderer draws its own character shadow.
7. Keep visual animation separate from gameplay timing: frame playback must never decide hit success, damage, status duration, or progression.
8. Record source dimensions, cell dimensions, frame count, frame duration, anchor, and import settings in the manifest.

## Import tool

Use `tools/sprite_import/import_sprites.py` with a per-sheet JSON configuration. The tool reads the original ZIP without modifying it, validates configured cell geometry, exports frames in row-major order, and writes an import report with source hashes and frame counts. It currently does not infer direction labels, normalize anchors, resize frames, or decide licence permissions; those remain explicit review steps.

## Engine integration target

The current game is a Java/LibGDX Shattered Pixel Dungeon fork. The eventual integration should use dedicated sprite classes and atlas entries, with registrations in the game's asset-loading layer. Do not replace gameplay classes or balance constants as part of a visual-only import.

## Current milestone boundary

The importer, 32-sheet character configuration (28 dedicated animations plus four master reference sheets), and local staging/test tools are committed on the documentation feature branch. No third-party image binaries have been committed, no APK has been produced.
