# Character renderer integration plan

## Confirmed engine contract

The game uses the following existing classes:

- `CharSprite` extends `MovieClip` and owns movement, attack/operate callbacks, shadows, health indicators, and status visuals.
- `MobSprite` extends `CharSprite` and owns monster sleep/death-fade behaviour.
- `MovieClip.Animation` stores frame UV rectangles and a frame delay; `MovieClip.play` applies those UVs to the current texture.
- `TextureFilm` builds frame UVs from a texture and fixed cell dimensions.
- `Mob.spriteClass` selects the visual class for a monster.

This makes a `MobSprite` subclass the safest first integration point. It keeps combat and actor logic untouched.

## Animation texture strategy

The importer now writes one `sheet.png` per configured animation in addition to the individual frames. The runtime sprite can register each animation with its own texture path and `TextureFilm`. When an animation starts, the sprite switches to that animation's texture before delegating to the existing `CharSprite.play` implementation.

This avoids needing to merge unrelated animations into one atlas and keeps each source strip's original cell geometry intact.

## First integration scope

1. Add a reusable imported-character `MobSprite` adapter.
2. Register idle, run, attack, and death animations for Slime, Demon_A, and Blood Monster_A.
3. Keep Human Soldier as a later hero/NPC visual task; `HeroSprite` has additional camera, disguise, armor-tier and class-specific behaviour.
4. Add a local asset staging script/instructions to copy approved `sheet.png` files into `core/src/main/assets/sprites/system/<character>/<animation>.png`.
5. Only then assign `spriteClass` to concrete mobs and run Gradle/Android builds.

## Important constraints

- No third-party binaries belong in this source-control branch at this stage.
- Do not assign a new sprite class to a mob until all referenced runtime textures are staged in the local game project.
- The first implementation is visual-only. PROJECT SYSTEM remains authoritative for damage, status effects, abilities, rarity, progression, and encounter outcomes.
- Animation FPS values are presentation tuning, not combat timing.
- The source strips are single-direction animation sequences until direction mapping is visually confirmed. Do not imply four/eight-direction support.
- Existing sprite shadows remain enabled through `CharSprite.link`; use no-shadow source art.

## Validation still required

- Run importer against the actual local ZIP archives and inspect the generated sheets.
- Verify texture paths are copied into the correct game asset root.
- Compile the game fork and run a desktop smoke test.
- Test each animation and death fade in-game.
- Build and install an Android APK only after the desktop and Gradle checks pass.
