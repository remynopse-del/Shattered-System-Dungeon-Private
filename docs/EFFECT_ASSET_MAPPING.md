# Free effects import mapping

This file covers the first seven effect animations selected from the supplied **Super Pixel Effects Gigapack Free Version 3.4.0** archive. Every selected ID was checked against `asset_list.txt` and is explicitly marked `[Free]`. Only the small variants are configured to reduce texture memory on Android.

| Asset ID | Effect category | Cell size | Grid | Frames | FPS |
|---|---|---:|---:|---:|---:|
| `attack_claw_001` | Claw attack | 32×32 | 4×2 | 8 | 15 |
| `attack_slash_001` | Slash attack | 32×32 | 4×4 | 16 | 15 |
| `spell_attack_up_001` | Attack-up visual | 64×64 | 18×1 | 18 | 15 |
| `spell_haste_001` | Haste visual | 64×64 | 29×1 | 29 | 15 |
| `spell_heal_001` | Healing visual | 64×64 | 16×1 | 16 | 15 |
| `spell_poison_001` | Poison visual | 64×64 | 17×1 | 17 | 15 |
| `lightning_burst_001` | Lightning burst | 32×32 | 8×1 | 8 | 15 |

The source guide specifies 15 FPS (about 66.7 ms per frame). The importer preserves the original grid and does not resize or recolor the effects.

## Gameplay boundary

These are visual effect IDs, not PROJECT SYSTEM ability definitions. They do not define ability names, costs, damage, duration, status chance, rarity, or progression. The future effect registry must be bound to abilities that are actually defined in PROJECT SYSTEM. Until then, the mappings are visual-only and provisional.

## Licensing

The selected small variants are explicitly listed as `[Free]`. The pack licence permits bundling assets inside a game/application with attribution and prohibits standalone re-upload. Required credit: **Super Pixel Effects Gigapack — Will Tice / unTied Games**. Do not commit extracted files or distribute a standalone effect pack.
