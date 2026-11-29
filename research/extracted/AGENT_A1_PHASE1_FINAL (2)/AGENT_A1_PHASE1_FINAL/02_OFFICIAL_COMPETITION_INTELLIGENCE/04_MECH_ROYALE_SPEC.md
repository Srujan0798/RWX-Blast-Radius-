# Builders — Mech Royale: official technical specification

**Official page:** https://www.joinbuilders.org/buildathon/tracks/builders  
**Full protocol:** https://www.joinbuilders.org/buildathon/tracks/builders/files/protocol.md?inline=1  
**Protocol version:** `mechfight/1`  
**Scorer version:** `builders-3`  
**Snapshot:** 2026-11-21.

## 1. Game and objective

One bot pilots one mech in a 16-mech free-for-all set on the Ohio State campus (between Ohio Stadium and the Oval). The server is authoritative; the bot sends intentions only. Placement matters more than kills: score is mean of `16 - place`; a win gives 15 and death first 0. Same-tick deaths share placement; if game clock expires, survivors are ranked by HP. The zone closes over roughly seven minutes, and matches end when one mech remains or at 8:00, whichever happens first.

The page describes the zone as closing over about seven minutes; protocol defaults state the last circle closes by about 6:55. All dynamic values should be read from `hello.config` rather than assumed fixed.

## 2. Packaging and communication

- Submit a public GitHub repo with Dockerfile at top level; root repo size ≤20 MB at submitted commit.
- Use the official Python or TypeScript starter wrapper or implement protocol directly; build on linux/amd64 with network for ≤10 minutes; pin package versions because finalists are rebuilt.
- Runtime is offline; vendor dependencies into image.
- Runtime UID 65534 (nobody), no root, read-only filesystem except `/tmp` (64 MB); package installs must be system-wide; no `/root` or user-local paths.
- Protocol is newline-delimited UTF-8 JSON on stdin/stdout. Each raw line ≤64 KiB. Flush stdout after every response. Stdout contains protocol messages only; logs to stderr.
- Match lifecycle: one `hello`; bot replies `ready` within `hello_budget_ms` (20 seconds, includes container start); then observation/action loop ten times per match-second; final `end` message, then stdin closes and bot exits.
- Each action must echo the observation's `tick`. An observation action is due within 50 ms wall time (one CPU).
- Server sends 16 observations together, waits until all bots answer or the deadline, then applies actions and simulates two ticks (0.1 s match time). A mech receives no observations after death, only `end`.
- Missing/late response retains continuous parts of last action (`move`, `boost`, `aim`) and drops one-shot parts (`fire`, `jump`, `reload`, `pick`, `take`, `drop`). After 1.0 s without a valid answer it idles (no movement, aim held). A process crash leaves the bot idle; match continues and scores it.

## 3. `check/check.py` — conformance, not game evaluation

The official checker uses standard library and feeds a recorded hello plus 300 observations from a real match. It checks:

- `ready` arrives within hello budget;
- one schema-valid action per observation, echoing `tick`;
- timing within `tick_budget_ms`; more than 2% late responses fails; late pass can be retried with fresh bot up to three passes and best counts;
- if observations queue, answer only the newest;
- debug drawings obey size caps;
- process exits cleanly after `end`.

The documentation explicitly states the recorded observations do not react to bot actions. Therefore passing conformance does **not** establish strategic strength or demonstrate match simulation quality. The scorer runs the check under the same sandbox; a bot that passes only outside the sandbox is rejected.

## 4. Runtime sandbox

- CPU: 1 core.
- RAM: 512 MB, no swap.
- Network: none.
- Filesystem: read-only; writes only to `/tmp` (64 MB).
- UID: 65534, no root/capabilities.
- Processes/threads: at most 128.
- Static map mounted read-only at `/arena`.
- Raw protocol line cap: 64 KiB.
- Build: linux/amd64, network allowed, ≤10 minutes; dependencies must be in image for offline runtime.

## 5. Messages, observations and actions

Server messages: `hello`, `obs`, `end`. Bot messages: `ready`, action. The machine-readable JSON Schema is `mechfight.schema.json` (draft-07), described as included in the starter kit alongside the protocol; it was not exposed as a separate text link in the readable page.

`hello` provides protocol, slot, bot seed, map directory/files, and complete config for match, bot, mech, vision, sound, weapons, projectiles, cubes, crates, loot, NPCs, drops, zone, replay, debug and upgrades. `seed` belongs to the bot slot and can seed its RNG; it is not the match seed. Read config values rather than hard-coding defaults.

`obs` categories documented:
- `self`: position, velocity, current aim, health/energy, grounding, cubes/upgrades, zone state, weapon slots/cooldowns/ammo/charge and post-upgrade stats;
- `mechs`: visible mechs and NPC drones, with positions/velocities/aim/HP (if configured), carried weapons and laser-charging state;
- visible enemy projectiles;
- visible crates and cubes;
- visible weapon pickups;
- sounds heard since last observation;
- visible laser/lightning beams;
- events that happened to this mech (damage, hit, effects, drop, kill, pickup, upgrade, take/drop success/failure);
- supply drops (known once called);
- always-known zone state;
- pending upgrade `offer` or null.

Information is partial: vision has near-range and aim-centred field-of-view/line-of-sight rules; enemy mech/NPC current positions are remembered for five seconds after they leave view. Other objects are listed only while seen. Sound gives bearing (with Gaussian error), coarse distance and age but not source identity.

Actions can include:
- required `tick` echo;
- `move` horizontal world vector (length clamped to 1; shorter vector walks slower);
- `boost` (run on ground or jet upward in air, draining energy);
- `jump` (if grounded);
- `aim` desired yaw/pitch (actual torso aim slews at configured turn/pitch rates; pitch is clamped);
- `fire` trigger state for weapon slots 0 and 1;
- `reload`;
- `pick` choice index for pending upgrade offer;
- `take` pickup ID;
- `drop` slot index for swap/drop;
- optional debug drawings.

Each action applies for two simulation ticks (0.1s). Unknown fields are ignored and missing fields take defaults. Debug drawing is not part of scoring behavior; caps include 64 lines, 64 points, 16 texts, 80 chars/text, 8,192 serialized bytes per drawing and 8 MB per-match drawing bytes.

## 6. Physical world and mechanics

### Coordinates and geometry

- Units: metres, seconds and radians. Axes: x east, y north, z up. Yaw from +x counter-clockwise; pitch positive upward.
- Mech is vertical cylinder radius 2.5m, height 9m; `pos` represents feet/bottom centre. Center of mass z+4.5, eyes z+8, gun muzzle z+7, mortar tube z+9.5. Shot origin is 3m along aim unless a wall is closer.
- Movement accelerates toward commanded velocity: defaults ground 58.5 m/s², air 12 m/s². Walls block normal movement while allowing slide; step-up ≤1.2m; slopes >50° cannot be walked up; jet/boost needed for taller ledges. Bridges/overhangs and roof edges have specified collision behaviour. 100 energy climbs ~60m; gravity 22m/s².
- Static map is identical across matches; spawn positions, crates, NPCs, loot, zone and supply drops are randomized.

### Health, rear armour and zone

- Start 1,400 HP. Regeneration: after 5s without dealing/taking damage, 45 HP/s, except outside zone. Zone damage resets regen timer and armour does not reduce zone damage.
- A hit from outside torso front arc (default 180° centered on aim yaw) causes 1.5× damage. `damaged.rear` signals a rear hit.
- Zone is a circle shrinking in phases. Defaults: radius 560 → 380 → 240 → 140 → 70 → 25 → 0m; damage 20, 35, 60, 100, 160, 260 HP/s. Last circle closes by ~6:55; match ends by 8:00.

### Weapons

| Weapon | Official mechanics (defaults) |
|---|---|
| Gun | 252 m/s straight projectile; 45 damage; 0.24s cooldown; 12-round magazine; 2.4s reload; Gaussian spread; no projectile drop; lead moving targets. Starting weapon, slot 0. |
| Mortar | 72 m/s shell; gravity 22 m/s²; max range ~235m at 45°; 200 direct damage + 160 splash falling to 30% at 7m radius, blocked by walls; own splash damages self at 50%; concussion knockback 16m/s and energy drain 45 (scaled by falloff). |
| Laser | Charge up to 0.75s; full damage 315 at 280m; at least 35% at min charge; fire on release; minimum charge 0.15s; auto-fire after full charge plus 2s; 1.65s cooldown; charging halves movement speed, is visible/audible; +60% cook-off damage to mech carrying mortar. |
| Lightning | Nearest target within 45m and 30° yaw cone, line of sight; 60 damage; chains up to 2 more targets within 14m at ×0.7 damage/jump; 3 energy, 0.25s cooldown; shorts laser for 2s. |

Weapon relationship: laser counters mortar; mortar counters lightning; lightning counters laser; gun is neutral. Weapon pickup choice matters. Trees block vision but not shots; buildings/bridges/terrain stop relevant shots.

### NPCs, crates, loot and drops

- 12 NPC drones per match, 350 HP, with limited leash and 25-damage bullets; each drops 2 cubes; no zone damage. Cubes go to closest eligible mech; tie to lower ID.
- 36 crates, 300 HP, yield one cube and have 0.5 default weapon-drop probability.
- 40 floor weapon spawns by default, plus crate and dead-mech drops. Random weights mortar/laser/lightning 1:1:1. Can't carry two weapons of same type; swap requires `drop` slot; picked weapon has equip/cooldown delay.
- Three supply drops called at 70, 140 and 210s, land 25s later, inside future zone. Alone in 8m ring for 4s earns 3 cubes, full HP and energy. Presence of two or more freezes capture; ring empty or sole holder changes resets clock.

### Vision and sound

- Eye height `pos.z + 8`. Near vision 45m in any direction if line of sight; farther vision up to 200m within 120° yaw wedge centered on torso aim, with buildings blocking line of sight. Tree canopy partially blocks/fades vision; trunks block sight but not shots.
- Mechs/NPCs remain tracked at their real current positions for 5s after leaving view. Other items appear only when visible.
- Sound ranges (defaults): gun 320m; mortar launch/explosion 420m; laser 380m; laser charge 140m; lightning 160m; jet 90m; death 600m; crate 220m; NPC gun 200m; step 40m; boost 90m; reload 60m; supply drop 600m. Bearing noise sigma ~7°. Coarse distance bands: near <60m, mid <160m, far otherwise. Sound does not identify the maker.

### Cubes and upgrades

- Each cube adds 4% max HP (heals difference) and 4% damage up to 10-cube stat cap, while size grows 5% per cube without cap, increasing hit size and eye/muzzle height.
- Mech kills drop all its cubes plus two.
- Upgrade offers occur at configured cube thresholds (default 1,3,6,10,15,21...). Select an offer choice by index before expiry; default choice 0 applies after 5s. Full upgrade modifications are in `hello.config.upgrades`.

## 7. Map data

Static map under `hello.map.dir` (Docker `/arena`):
- `v2/world.json`: bounds, terrain grid description, solid prisms (buildings/stadium/bridges), polygons and holes, tree field data, rules. Scenery arrays identified as ignored by server are not collision/sight/shot geometry.
- `v2/terrain.i16`: little-endian int16 centimetres; grid 1070 × 724, row-major, 1m step; height sample can be bilinearly interpolated.

## 8. Scoring, practice and final

- Metric: mean `(16 - place)` over every match in run; higher is better.
- Baseline: 1.15 points (Python example bot); scorer version `builders-3`.
- Practice: 48 matches vs 15 house bots (4 easy, 4 medium, 4 hard, 3 expert) acting as one squad: shared vision, no attacks on each other, hunts weakest first (one early; more as player count shrinks; all late). Practice seeds are private and fixed during event; bot does not see match seed; slot/spawn vary.
- Submission rate: 4/hour. Build and checker failures rejected and do not change best score. A bot that crashes/stops responding after match starts stays a sitting target and is scored.
- Keep public repository and all submitted commits available until results publish.
- At cutoff selected submission locks with its practice score. Top 32 practice teams qualify; each plays 16 matches in 16-mech free-for-alls on new seeds. Top 16 by qualifying mean advance; then all 16 play a 64-match series in 16-mech free-for-alls on new seeds. Last four play live at venue and count equally. Finalist ranking is based on series mean alone; earlier submission breaks ties. Organizers may adjust match counts before final, not after. If fewer than 32 teams all play qualifying; if ≤16, all play series; expert house bots fill vacancies.

## 9. Not inspected / limitations

The full 393-line text `protocol.md` was accessed. `mechfight-kit.tar.gz` was not downloaded because the binary archive retrieval path rejected the archive. Consequently, the starter README, exact draft-07 `mechfight.schema.json`, `check/check.py` implementation, map files, wrapper code and Dockerfiles were not inspected directly. Their existence and described role are established by the protocol document, but exact implementation behavior beyond that document remains unverified.
