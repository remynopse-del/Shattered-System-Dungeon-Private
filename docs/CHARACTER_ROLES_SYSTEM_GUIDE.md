# Character roles and usage guide

## Source-of-truth order

1. PROJECT SYSTEM is authoritative for attributes, combat, progression, abilities, status effects, encounter selection, rarity, rewards, and simulation outcomes.
2. Shattered Pixel Dungeon supplies the existing grid, actor, rendering, save, and input framework while it is being adapted.
3. He Who Fights with Monsters is a thematic design reference only: use its broad ideas of distinctive monster ecologies, meaningful monster threat progression, essence-affinity identity, skill growth, and factions/adventurer roles.
4. Asset appearance is a visual clue, not proof of a creature's powers, intelligence, rarity, rank, or story.

Do not copy HWFWM characters, prose, named factions, named abilities, or exact lore. Build original creatures and setting details. Where PROJECT SYSTEM does not yet define a mechanic or catalogue entry, mark it unresolved rather than inventing a canon rule.

## Current PROJECT SYSTEM implementation boundary

The current Python simulation kernel (engine 0.1.0, ruleset project-system-core v1) defines attributes from 0 to 100, 100 XP per level, a level cap of 100, deterministic seeded skill checks and combat rolls, skill-unlock prerequisites, inventory stack validation, quest state transitions, and replay-verifiable event history. These are the implemented foundations to preserve. The full bestiary, monster rank catalogue, race/class definitions, ability and spell catalogues, status-effect rules, loot tables, faction relationships, and creature-specific stats are not yet authoritative in this kernel. Do not fill those gaps by assuming HWFWM mechanics are already part of PROJECT SYSTEM.

## Initial visual-to-world assignments

| Supplied art | Proposed role | Behaviour direction | Still unresolved |
|---|---|---|---|
| Monster Slime | Early ecosystem ooze; common low-threat creature candidate | Simple needs and habitat response; scavenging/decomposition or territorial behaviour can be considered after ecology rules are defined | Actual tier, attributes, attacks, splitting, resistances, drops, rarity |
| Demon_A | Demon-type hostile creature candidate | Stronger threat silhouette; may be intelligent or faction-linked only if a future bestiary entry establishes it | Rank, intelligence, faction, skills, elemental/essence affinity, loot |
| Blood Monster_A | Blood-affinity predator candidate | Aggressive predator presentation; do not assume life drain, bleeding, regeneration, or blood magic from the artwork alone | Actual blood abilities, status effects, tier, habitat, rarity, drops |
| Human Soldier Sword & Shield | Human NPC archetype: guard, mercenary, adventurer, ally, or hostile based on world state | Use as a faction/quest participant with schedules, needs, relationships, and context-aware reactions when those systems are connected | Race/class definitions, faction identity, equipment stats, disposition, recruitability |

These are provisional design roles, not implemented PROJECT SYSTEM bestiary entries. The four sprite classes are visual adapters only; they do not grant the represented creature any gameplay ability.

## How HWFWM should guide the design

- Ecology before random spawning: creatures should have habitats, needs, prey/threat relationships, and reasons to appear in a place.
- Threat should be legible: visual design, encounter clues, and System assessment should communicate danger without making the sprite itself determine stats.
- Affinity should create identity: if PROJECT SYSTEM later defines an essence/affinity system, use it to make creature abilities and resistances coherent. Do not infer affinity mechanics solely from red colouring or demon imagery.
- Progression should have meaningful steps: growth and skill unlocks should follow PROJECT SYSTEM's defined XP, level, and skill rules. Avoid arbitrary power jumps.
- People belong to a world: human soldiers should be capable of being allies, rivals, guards, mercenaries, or ordinary NPCs depending on faction and relationship data, not permanently hostile by default.
- The System is restrained: communicate important discoveries, warnings, and progression events; preserve silence for routine movement and low-significance events.

## Animation-to-event mapping

- idle: no current movement/action; loop.
- walk: actor movement; loop only while moving.
- attack1 / attack01: default attack presentation.
- attack2 / attack02: alternate attack presentation, only when the actor's already-resolved action selects that visual.
- block: block/parry presentation only after a rules-defined defensive event.
- hurt: damage reaction after damage has already been resolved.
- jump_fall: movement presentation for a jump/fall event; not a gameplay movement rule.
- death: terminal death presentation after the actor's state is dead.

The engine must never wait for an animation frame to decide whether an attack hits or how much damage is dealt. Animations may complete callbacks needed for visual sequencing, but combat results are calculated by game rules first.

## Implementation boundary

- All 28 dedicated animation strips are configured for local import and staging.
- Four master sheets are imported to the audit output as reference material. They are not staged into the APK until their row/direction semantics are confirmed.
- No effect pack is included in this milestone.
- Human Soldier remains an NPC/ally sprite prototype. It does not replace HeroSprite or the player's class/armour/avatar system.
- Final monster-to-Mob class assignments wait for PROJECT SYSTEM bestiary records and approved balance values.
