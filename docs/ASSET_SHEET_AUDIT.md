# Source sheet geometry audit

Inspected the ZIP attachments supplied in the email titled **Pixel d**. This audit records dimensions and frame counts only; no source images are committed here.

## FreeCharacters Animations Asset Pack

The character sheets use 96×96 cells. The selected no-shadow sheets have the following geometry:

| Character | Animation sheet | Dimensions | Cells |
|---|---|---:|---:|
| Human Soldier Sword & Shield | Main directional sheet | 960×768 | 10×8 = 80 |
| Human Soldier Sword & Shield | Attack 1 | 768×96 | 8 |
| Human Soldier Sword & Shield | Attack 2 | 768×96 | 8 |
| Human Soldier Sword & Shield | Block | 576×96 | 6 |
| Human Soldier Sword & Shield | Death | 960×96 | 10 |
| Human Soldier Sword & Shield | Hurt | 384×96 | 4 |
| Human Soldier Sword & Shield | Idle | 576×96 | 6 |
| Human Soldier Sword & Shield | Jump/Fall | 576×96 | 6 |
| Human Soldier Sword & Shield | Walk | 768×96 | 8 |
| Monster Slime | Main directional sheet | 960×768 | 10×8 = 80 |
| Monster Slime | Attack 1 | 768×96 | 8 |
| Monster Slime | Attack 2 | 768×96 | 8 |
| Monster Slime | Block | 576×96 | 6 |
| Monster Slime | Death | 960×96 | 10 |
| Monster Slime | Hurt | 384×96 | 4 |
| Monster Slime | Idle | 576×96 | 6 |
| Monster Slime | Jump/Fall | 576×96 | 6 |
| Monster Slime | Walk | 768×96 | 8 |

The main 10×8 sheets contain multiple directional/pose rows. Their row and column semantics must be mapped visually before assigning game-facing direction names.

## Tiny RPG Character Asset Pack 02

The no-shadow character animation strips use 100×100 cells:

| Character | Animation | Dimensions | Frames |
|---|---|---:|---:|
| Blood Monster_A | Main directional sheet | 800×600 | 8×6 = 48 |
| Blood Monster_A | Attack 01 | 800×100 | 8 |
| Blood Monster_A | Attack 02 | 800×100 | 8 |
| Blood Monster_A | Death | 400×100 | 4 |
| Blood Monster_A | Hurt | 400×100 | 4 |
| Blood Monster_A | Idle | 600×100 | 6 |
| Blood Monster_A | Walk | 800×100 | 8 |
| Demon_A | Main directional sheet | 800×600 | 8×6 = 48 |
| Demon_A | Attack 01 | 700×100 | 7 |
| Demon_A | Attack 02 | 700×100 | 7 |
| Demon_A | Death | 400×100 | 4 |
| Demon_A | Hurt | 400×100 | 4 |
| Demon_A | Idle | 600×100 | 6 |
| Demon_A | Walk | 800×100 | 8 |

The 8×6 main sheets require visual inspection to map rows and columns to directions/poses before gameplay integration.

## Import tool validation

The configured importer was run locally against the supplied character archives. All 28 dedicated animation strips (186 frames) were imported and normalized; alpha-bound checks confirmed that no visible pixels were clipped. The four 10×8/8×6 master sheets are now included as reference imports in the configuration; their direction/pose semantics remain unassigned. These local imports are not distributable asset packs and are not committed to Git.
