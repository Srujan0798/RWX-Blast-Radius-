# Builders Mech Royale — Complete Technical Specification

**Evidence Type:** [VERIFIED FACT] (track page) + [PARTIALLY VERIFIED] (protocol.md truncated)
**Primary Source:** https://www.joinbuilders.org/buildathon/tracks/builders (SRC-004, fetched 2026-11-21)
**Secondary Source:** https://www.joinbuilders.org/buildathon/tracks/builders/files/protocol.md?inline=1 (SRC-004-PROTO, fetched 2026-11-21, TRUNCATED at section 5)

---

## A. Game Environment

### Objective
Code the AI for a mech in a 16-way 3D battle royale on the Ohio State University campus (Ohio Stadium to the Oval). Last mech standing wins.

### Arena
- 3D environment with buildings, rooftops, and trees
- Zone closes in over about seven minutes
- Map data mounted read-only at `/arena`

### Match Structure
- 16 mechs per match
- Match duration: approximately 7 minutes (zone closure time)
- Every mech starts with an arm gun
- Additional weapons (mortar, charged laser, lightning) picked up during match
- Power cubes from kills and crates buy upgrades

### Scoring Principle
"Placement counts, not kills: dying first with five kills scores worse than surviving to the end with none." [VERIFIED FACT]

---

## B. Bot Communication Protocol (mechfight/1)

### Transport
- JSON lines on stdin and stdout
- One JSON object per line, UTF-8, `\n`-terminated
- At most 64 KiB per line (raw line length, trailing spaces count)
- Flush stdout after every line (use `-u` flag)

### Message Flow
```
server → bot:   {"type":"hello", ...}           (once)
bot → server:   {"type":"ready", ...}           (within hello_budget_ms = 20s)
loop (10 times per match-second while alive):
  server → bot: {"type":"obs", "tick":N, ...}
  bot → server: {"tick":N, ...action...}         (within tick_budget_ms = 50ms)
server  bot:   {"type":"end","place":P,"kills":K}  (then stdin closes)
```

### hello (server → bot)
```json
{
  "type": "hello",
  "protocol": "mechfight/1",
  "slot": 3,
  "seed": 2873465123,
  "map": { "dir": "/arena", "files": ["v2/world.json", "v2/terrain.i16"] },
  "config": { "match": {...}, "bot": {...}, "mech": {...}, ... }
}
```
- `slot`: mech id for this match (0–15)
- `seed`: fixed per slot, use for RNG seeding (NOT the match seed)
- `config`: complete rule set the server uses — read numbers from here instead of hard-coding

### ready (bot → server)
```json
{"type": "ready", "name": "my-bot"}
```
- `name` ≤ 32 characters, control characters removed

### obs (server → bot)
Contains:
- `self`: full mech state (position, velocity, aim, HP, energy, weapons, upgrades, in_zone)
- `mechs`: other mechs and NPCs (position, velocity, aim, HP, weapons visible)
- `projectiles`: active projectiles
- `crates`, `cubes`, `pickups`: loot and resources
- `sounds`: sound events
- `zone`: current zone state
- `t`: match time, `tick`: decision tick, `alive`: mechs still alive

### action (bot → server)
Must echo the observation's `tick`:
```json
{"tick": 508, "move": [...], "aim": [...], "fire": true, ...}
```

### end (server → bot)
```json
{"type": "end", "place": 3, "kills": 2}
```

---

## C. Observation and World Model

### Available Information (from obs message)
- **Self state:** position, velocity, aim direction, HP, max HP, energy, max energy, grounded status, cubes, upgrades, in_zone, weapons with cooldown/ammo/reload, stats after upgrades
- **Other mechs:** id, kind (mech or npc), position, velocity, aim, HP, max HP, cubes, visible weapons, charging status
- **Projectiles:** id, position, velocity, owner, weapon type
- **Crates/Cubes/Pickups:** position, type, availability
- **Sounds:** position, type, source
- **Arena map:** via `/arena` files
- **Zone:** center, radius, damage, closure rate
- **Configuration:** all game parameters (weapon stats, mech stats, zone behavior, etc.)

### Information the Bot Must Infer
- Opponent intentions and strategies
- Threat levels and targeting priority
- Optimal positioning and movement
- Weapon selection and timing
- When to engage vs. flee
- Zone closure trajectory
- Loot priority

---

## D. Action Interface

### Movement
- `move`: movement vector/intention
- `boost`: speed boost activation

### Combat
- `aim`: aim direction [yaw, pitch]
- `fire`: fire weapon
- `reload`: reload current weapon
- `weapon selection`: switch between available weapons

### Mobility
- `jump`: jump action

### Loot
- `pick`: pick up item
- `take`: take item
- `drop`: drop item

### Upgrades
- Upgrade actions using collected cubes

### Action Constraints
- Must echo observation's `tick` exactly
- One action per observation
- Late answers are skipped
- No valid answer in time → coast (keep move/aim), then idle after 1.0s

---

## E. Runtime Restrictions

### Decision Budget
- **50 ms per tick** (10 ticks per match-second)
- Measured by server from sending `obs` to reading bot's line
- CPU capped to 1 core
- Late answers: skipped, mech coasts then idles

### Container Resources
- 1 CPU
- 512 MB RAM
- No swap
- No network access at runtime
- Read-only `/arena` map
- Writable `/tmp` only (64 MB)
- No root (uid 65534)
- At most 128 processes and threads

### Build Environment
- linux/amd64
- Network ON during build
- 10-minute build limit
- Pin versions (finalists rebuilt)
- Repository at most 20 MB

### Conformance Check (check/check.py)
Verifies:
- Sends `ready` within hello budget
- Sends one schema-valid action per observation, echoing `tick`
- Answers within `tick_budget_ms` (more than 2% late fails)
- Answers only newest observation when several queued
- Debug drawings within caps
- Exits cleanly after `end`

**Important:** `check/check.py` is NOT a simulation. Observations do not react to actions.

---

## F. Scoring

### Placement Points Formula
Each match gives: `16 - place` points
- 1st place: 15 points
- 16th place: 0 points
- Same-tick deaths share a placement

### Final Score
Mean of `(16 - place)` across all matches played.

### Baseline
1.15 placement points (starter Python example bot)

### Tie-Breaking
Earlier submission wins a tie.

### Scorer Version
builders-3

---

## G. Practice vs Final Structural Mismatch (Critical Risk)

### Practice
- 48 matches against 15 house bots
- House bot composition: 4 easy, 4 medium, 4 hard, 3 expert
- House bots act as **one squad**: share vision, never fight each other, hunt player weakest-first
- One early, more as player thins them out, all of them late
- Practice seeds are private and fixed all event
- Bot never sees the seed; slot and spawn vary each match

### Final Qualifying
- Top 32 teams from practice board
- 16 matches each (16-mech free-for-alls)
- Against other qualifiers on NEW seeds

### Final Series
- Top 16 by qualifying mean advance
- 64-match series (16-mech free-for-alls)
- On NEW seeds
- Last 4 matches played live at venue (count same)
- Series mean alone decides finalist rankings

### Structural Mismatch Problem
**[VERIFIED FACT]** "Practice plays 48 matches against 15 house bots (4 easy, 4 medium, 4 hard, 3 expert) acting as one squad: they share vision, never fight each other, and hunt you weakest first."

**[VERIFIED FACT]** Final: "16-mech free-for-alls against other qualifiers on new seeds."

**Implication:** A strategy optimized to exploit coordinated house bots (e.g., kiting, corner camping, predictable aggression patterns) may fail catastrophically against independently-acting human-designed bots in free-for-all matches.

This is the single most significant structural risk of the Mech Royale track.

---

## H. Game Mechanics (from protocol.md sections 1–5)

### Coordinates and Units
- Units: meters, seconds, radians
- Axes: x = east, y = north, z = up
- Heights relative to ground at map origin (lat 40.0005, lon -83.0165)

### Yaw and Pitch
- Yaw: measured from +x (east) counter-clockwise
  - 0 = east, π/2 = north, ±π = west
- Pitch: up-positive
- Direction vector: `[cos(pitch)·cos(yaw), cos(pitch)·sin(yaw), sin(pitch)]`

### Mech Dimensions
- Mech `pos` is the feet (bottom center)
- Vertical cylinder: radius 2.5 m, height 9 m
- Center of mass: `pos.z + 4.5`
- Eyes: `pos.z + 8`
- Gun muzzle: `pos.z + 7`
- Mortar tube: `pos.z + 9.5` (height + 0.5)

### Shot Origin
Every shot leaves `radius + 0.5` = 3.0 m out along the aim.
Less if a wall is closer (nothing fires from inside geometry).

### NPC Dimensions
- Radius: 1.8 m
- Height: 3.5 m

### Protocol.md Truncation Note
The fetched protocol.md was truncated at section 5 (Messages / obs content). Sections 6+ covering weapons, projectiles, vision, sound, NPCs, zone behavior, pickups, and upgrades were not captured. These details are documented in the starter kit (`mechfight-kit.tar.gz`) which should be downloaded for complete specification.

---

## I. Competitive Landscape (Live Snapshot)

**Source:** https://www.joinbuilders.org/buildathon/leaderboard (SRC-005, fetched 2026-11-21)
**Teams:** 180
**Status:** Live

| Rank | Team | Score | Gap from Best |
|---|---|---|---|
| 1 | 2696 | 5.60 | — |
| 2 | scorpion | 5.58 | -0.02 |
| 3 | A-bot LLC | 5.58 | -0.02 |
| 4 | AT | 5.52 | -0.08 |
| 5 | benchmaster | 5.50 | -0.10 |
| Baseline | — | 1.15 | — |

**Key Observations:**
- 4.87x improvement from baseline to best
- Top 5 compressed within 0.10 points
- Theoretical maximum for 16-mech matches: mean of 15 to 0 = 7.5 (but actual max lower due to same-tick sharing)
- Top scores are near the practical ceiling
- Practice/final mismatch means practice dominance does not guarantee final success
