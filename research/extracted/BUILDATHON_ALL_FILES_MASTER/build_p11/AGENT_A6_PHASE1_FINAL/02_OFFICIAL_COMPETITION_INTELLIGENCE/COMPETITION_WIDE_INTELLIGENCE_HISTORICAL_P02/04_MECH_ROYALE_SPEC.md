# 04 — BUILDERS MECH ROYALE: COMPLETE TECHNICAL SPECIFICATION

P02 FILE 04 | AGENT A1 | 2026-11-21
PRIMARY SOURCE: S007 protocol.md — FULL DOCUMENT CAPTURED (459 lines, archived verbatim at
01_OFFICIAL_SOURCES/snapshots/S007_protocol_md_full_2026-11-21.md). Track page S004 for scoring/final.

## A. Game environment

- Objective: pilot a mech in a 16-mech free-for-all on the Ohio State campus (Ohio Stadium to the Oval); last mech standing wins; placement is what is scored. [S007 L2; S004 L5]
- Match length: zone closes over ~7 minutes ("The last circle closes by about 6:55. Matches end when one mech is left or at 8:00, whichever comes first"). [S007 §9]
- Zone: circle shrinking in phases. Starts radius 560 m at (41.3, -72.8); shrinks 380 -> 240 -> 140 -> 70 -> 25 -> 0 m. Outside the circle: dps HP per second (no armor, no regen). Damage per phase: 20, 35, 60, 100, 160, 260 HP/s. Before shrink_start the circle holds; between shrink_start and shrink_end the center and radius move LINEARLY to the next circle; the next circle is always entirely inside the current one. [S007 §9]
- Weapons: start with arm gun only; mortar, laser, lightning are loot. Power cubes from kills and crates buy upgrades. [S004 L5]
- Placement rules: "Placement is the order mechs die in: the last mech alive is 1st, the first to die is 16th. Mechs that die on the same tick share a placement. If the clock runs out, survivors are ranked by HP." [S007 §4]
- NPCs: 12 drone NPCs per match (see D/H below). [S007 §7]

## B. Bot communication protocol (mechfight/1)

- Machine-readable contract: mechfight.schema.json (JSON Schema draft-07); ServerMessage = hello|obs|end; BotMessage = ready|action. "Generate your types from it." [S007 L3]
- Lifecycle: server sends "hello" once; bot answers "ready" within hello_budget_ms (20 s; covers container start); then 10x per match-second while alive: obs -> action within tick_budget_ms (50 ms); on death or match end: {"type":"end","place":P,"kills":K}, stdin closes, exit. [S007 §2]
- Lockstep: "The server sends all 16 observations at once, waits until every bot answers or the 50 ms budget runs out, applies the actions, and simulates 2 ticks (0.1 s of match time). Scored matches run much faster than real time. A fast bot speeds up the match and is never at a disadvantage for answering early." [S007 §2]
- Tick echo required: every action carries "tick" equal to the observation's tick; mismatched/late answers are dropped. [S007 §2]
- No answer: mech COASTS — keeps continuous parts of the last action (move, boost, aim), drops one-shot parts (fire, jump, reload, pick, take, drop); after coast_s (1.0 s) of missed answers the mech idles (no movement, aim held). Crash = idle for the rest of the match (match continues; scored, not rejected). If observations queue up, answer only the newest. [S007 §2]
- Transport: one JSON object per line, UTF-8, \n-terminated, max 64 KiB per line (bot.max_line_bytes, raw line, trailing spaces count); flush stdout after every line; stderr = logs only (shown to you only when a submission fails the conformance check); bad lines (invalid JSON or over-length) are counted as bad lines and ignored; ready "name" cut to 32 chars, control characters removed. [S007 §3]
- hello content: protocol "mechfight/1", slot 0-15, seed (yours per-slot — seed your RNG with it; it is NOT the match seed), map {dir /arena, files [v2/world.json, v2/terrain.i16]}, config = COMPLETE rule set ("Read numbers from it instead of hard-coding them, because balance changes between matches"). [S007 §6]

## C. Observation and world model (per obs)

Fields [S007 §6, verbatim sample + field table]:
- tick (20 sim ticks/s), t (match seconds), alive (mechs still alive, NPCs excluded — "Your placement if you died now would be alive").
- self: id, pos (feet), vel, aim (ACTUAL torso aim — slews toward commanded at turn_rate; shots leave along THIS), hp/max_hp (1400 base), energy/max_energy (100), grounded, cubes, upgrades, in_zone, weapons[2] (slot or null; gun: cooldown/ammo/reload; laser: charge; each slot's stats after upgrades), stats (your mech numbers after upgrades: walk_speed, boost_speed, turn_rate, muzzle_height, eye_height, ...).
- mechs[]: everything VISIBLE right now — other mechs (kind "mech") and NPC drones (kind "npc"): id, pos, vel, aim (their torso aim), hp/max_hp (shown while vision.show_enemy_hp true), cubes, weapons (empty slots omitted), charging (their laser is charging; it fires along their aim when they let go).
- projectiles[]: visible enemy gun bullets, mortar shells, NPC bullets (pos + vel; shells fall at weapons.mortar.gravity); YOUR OWN projectiles are omitted.
- crates[] (visible, with HP), cubes[] (visible), pickups[] (visible ground weapons: id, kind, pos).
- sounds[]: everything HEARD since last observation (kind, bearing, dist, age); your own sounds are NOT reported; sounds do not say who made them; bearing is world-frame yaw with Gaussian error (sigma = bearing_noise_deg 7 degrees).
- beams[]: laser beams and lightning arcs by others since last obs that you could see (by, kind laser|lightning, path points, age; path starts at shooter's muzzle).
- events[]: things that happened TO YOU since last obs: damaged (amount, weapon, bearing, by, rear?), hit (target, amount, weapon, effect?, rear?), effect (cookoff | short | concuss, by), drop (id, cubes), kill (target), pickup (cubes), upgrade (id), took (id, kind, slot), dropped (id, kind, slot), take_failed (id, reason: gone|range|have|full|busy).
- drops[]: supply drops called and not taken (ALWAYS known, like the zone): lands_in, holder, progress.
- zone: current circle + NEXT circle + shrink window (always known).
- offer: pending upgrade choice or null.
Id ranges: mechs 0-15, NPCs 100+, crates 1000+, cubes 5000+, weapon pickups 8000+, supply drops 20000+.
AVAILABLE vs INFERRED (my lane note, INFERENCE): positions/HP of visible mechs and projectiles are GIVEN; off-screen enemy state, future positions (ballistic lead), sound-source identity (anonymous bearings with noise), and post-memory_s positions must be inferred/modeled by the bot.

## D. Action interface (bot -> server)

Action fields [S007 §6]: tick (required echo); move [x,y] world-frame desired direction (length clamped to 1; <1 walks slower; legs independent of torso); boost (ground: run at boost_speed draining energy; air: jet upward); jump (only if grounded); aim [yaw, pitch] (torso slews at turn_rate / pitch_rate; pitch clamped); fire [slot0, slot1] hold-trigger until next decision (2 ticks); reload (start gun reload early); pick (0-2 index into offer choices); take (pickup id within loot.pickup_radius 4 m horizontal and 4 m vertical); drop (slot 0/1 — with take: swap slot, old weapon lands at feet; alone: empty slot); debug (drawing, never affects the match; caps: 64 lines, 64 points, 16 texts, 80 chars/text, 8192 bytes serialized, 8 MB match cap).
Defaults apply for missing fields (aim defaults to previous commanded aim); unknown fields ignored. Each action applies for the 2 sim ticks until the next decision.
Weapon mechanics summary [S007 §7]: gun 252 m/s / 45 dmg / 0.24 s cd / mag 12 / reload 2.4 s / Gaussian spread / straight flight / must lead; mortar 72 m/s shell, gravity 22, max range ~235 m at 45 degrees, impact 200 + splash 160 falling to 30% at 7 m, walls block splash, own splash hurts self at 50%, concussion (knock 16 m/s, knock_up 9 m/s, drain 45 energy, scaled falloff); laser hold-to-charge up to 0.75 s, hitscan range 280 m, damage 35%..315 by charge, min_charge 0.15 s, auto-fire after full charge + 2 s hold, cooldown 1.65 s, half move speed while charging, publicly visible charging state + sound, cook-off +60% vs mech holding a mortar; lightning instant, nearest target within 45 m inside 30-degree cone with LOS, 60 dmg, chains up to 2 more within 14 m (x0.7 per jump), costs 3 energy, 0.25 s cd, fires without target, "short" debuff (laser holder loses charge, cannot charge 2 s).
- Weapon triangle: laser beats mortar (cook-off, outrange); mortar beats lightning (concussion); lightning beats laser (short); gun neutral.
- Rear armor: hits from outside the front arc (mech.front_arc_deg 180 degrees centered on aim yaw) deal x1.5 (mech.rear_mult); direction from the shot's path/origin/blast point.
- Health: 1400 HP; regen_delay 5 s without dealing/taking damage; regen 45 HP/s except outside zone; zone damage resets the timer; armor reduces weapon damage, NOT zone damage.
- Movement physics: ground_accel 58.5 m/s^2, air_accel 12; walls slide; step_up 1.2 m; slopes > 50 degrees unclimbable; bridges/overhangs with 9 m clearance walkable-under; eave slide-out up to 0.6 m per tick; roof-edge landing rule; 100 energy climbs ~60 m; gravity 22 m/s^2; map edge is a wall; overlapping mechs pushed apart.
- Vision: eye at pos.z + 8; see = LOS to center/top AND (near_range 45 m any direction [buildings block, canopy soft] OR range 200 m inside fov_deg 120-degree YAW wedge centered on torso aim; pitch does not matter); trunks block sight, NOT shots; trees' crowns fade vision (canopyDensity/canopyBlockT in world.json); seen mechs/NPCs keep being tracked at their REAL current position for memory_s 5 s after leaving view; crates/cubes/pickups/projectiles only while seen; where you aim is where you look.
- Sound carry ranges: gun 320, mortar launch 420, explosion 420, laser 380, laser_charge 140, lightning 160, jet 90, death 600, crate 220, npc_gun 200, step 40, boost 90, reload 60, supply drop 600 m. Steps: moving > 5 m/s (sound.step_speed) on the ground makes a step sound every 0.6 s; boosting makes boost sounds.
- NPCs: 12 per match, 350 HP, wander within npc.leash 30 m of home; shoot 25 dmg / 90 m/s bullets / 1 s cooldown at attackers or mechs within 45 m LOS while the drone is within 30 m of home; chase until target 90 m away or drone 60 m from home; drop 2 cubes; take no zone damage; cubes go to the CLOSEST mech within pickup radius (ties -> lower id).
- Crates: 36 per match, 300 HP, ~1/4 on rooftops; destroy -> 1 cube + weapon with probability loot.crate_weapon_chance 0.5.
- Weapon loot: 40 floor spawns at start (1/4 roofs) + crate drops + dead mechs' weapons (except gun); spawn weights mortar/laser/lightning 1:1:1; take is explicit within 4 m; goes to empty slot; both full -> send drop slot to swap (old weapon lands at feet); no two weapons of the same kind; equip delay max(loot.equip_s, its cooldown) (1 s gun, 1.65 s laser); a dropped gun keeps its ammo; cannot drop/swap a charging laser; same-tick take -> closer mech wins; ground weapons never despawn (zone closes over them).
- Supply drops: 3 per match, called at 70/140/210 s; land 25 s later on open ground inside the circle the zone is closing TO; visible to ALL from the call; stand inside the 8 m ring ALONE for capture_s 4 s -> 3 cubes + full HP + full energy; contested (2+ mechs) freezes the clock; ring emptied or a different sole mech -> clock restarts.
- Cubes and upgrades [S007 §10]: picking a cube (pickup_radius 3.5 m horizontal, 4 m vertical) gives +4% max HP (healing the difference) and +4% damage, up to stat_cap 10 cubes; killed mechs drop all their cubes PLUS two; each cube makes you 5% BIGGER with no cap (radius, height, eye, muzzle scale by 1 + 0.05 x cubes — a bigger mech is easier to hit but sees/shoots from higher). Upgrade offers fire when cube count reaches cubes.upgrade_thresholds (1, 3, 6, 10, 15, 21, ...): 3 distinct choices, answer "pick": i within 5 s (expires) else choice 0 auto-applied; offers queue; weapon upgrades bind to the MECH not the item (persist through drop/repick, up to max stacks); full list/effects in hello.config.upgrades (mul/add on self.stats or weapon stats).
- Map files [S007 §11]: the map is the SAME every match; spawns/crates/NPCs/loot/zone/supply drops random per match. v2/world.json: bounds, terrain grid description, prisms[] (kind building|stadium|bridge; base/top heights; ring polygon; holes; bridge base above ground — walk/shoot under), trees[] (block vision only), rules, and scenery the server IGNORES (blocks, stadium drawing, cars, parking, water, barriers, stats — none block movement/sight/shots; water does not slow). v2/terrain.i16: little-endian int16 CENTIMETERS, 1070 x 724 grid, 1 m step from (terrain.minX, terrain.minY), row-major, index j*nx+i, sample bilinearly.
- Versioning [S007 §12]: mechfight/1; fields may be ADDED within version 1, never removed or re-meaning; ignore unknown fields; breaking changes bump the version.

## E. Runtime restrictions

- Decision budget: 50 ms wall time per decision, measured server-side from sending obs to reading your line; CPU capped to 1 core. "Answer times vary by a few ms between runs and machines, so a bot that answers near the limit can score differently on a rerun." [S004 L14; S007 §2]
- Container: 1 CPU, 512 MB RAM (no swap), at most 128 processes and threads, no network, read-only filesystem, writable /tmp 64 MB, uid 65534 (not root — install packages system-wide at build, e.g. NOT pip --user), map read-only at /arena. [S007 §3]
- Build: linux/amd64, network on, max 10 minutes, pin versions because finalists are rebuilt; repo max 20 MB at the submitted commit; Dockerfile at repo top. [S004 L10-L11; S007 §1]
- Kit wrappers: python/mechfight.py (stdlib only), ts/mechfight.ts (no dependencies) — handle the stdin/stdout loop, typed messages, debug drawing; navigation/aiming/world model are yours. [S007 L4]

## F. Conformance check (check/check.py)

Feeds the bot a RECORDED hello and 300 observations from a real match; verifies [S007 §1]:
1. sends ready within the hello budget;
2. sends one schema-valid action per observation, echoing its tick;
3. answers within tick_budget_ms — MORE THAN 2% LATE FAILS (a late pass is retried with a fresh bot, up to 3 passes, best counts);
4. answers only the newest observation when several are queued;
5. keeps debug drawings inside the caps;
6. exits cleanly after end.
"It is not a simulation. The observations do not react to your actions." The scorer runs this same check with the exact match sandbox flags (--network none --cpus 1 --memory 512m --read-only --tmpfs /tmp:rw,size=64m --user 65534:65534 -v arena:/arena:ro) before matches — "a bot that passes only without them is rejected."
MY LANE DISTINCTION (VERIFIED from the document): the check validates PROTOCOL CONFORMANCE AND TIMING only. It says NOTHING about strategic effectiveness. A passing check = eligible to play; a competitive bot is a separate engineering problem (P07).

## G. Scoring

- Per match: 16 - place points (15 win, 0 first death; same-tick deaths share place; clock-out survivors ranked by HP).
- Score = mean over the matches played. [S007 §4]
- Practice: 48 matches against 15 house bots (4 easy, 4 medium, 4 hard, 3 expert) acting as ONE SQUAD — they share vision, never fight each other, hunt you weakest first (one early, more as you thin them, all of them late). Seeds private and fixed all event; slot and spawn vary each match. [S004 L24-L25]
- Submission: 4/hour; build + check + 48 practice matches per submission, usually a few minutes; leaderboard shows best practice score alongside the starter. [S004 L28]
- Final: chosen submission locks with its practice score; top 32 teams -> qualifying round of 16 matches (16-mech free-for-alls) vs other qualifiers on NEW seeds; top 16 by qualifying mean advance (announced WITHOUT scores); all 16 play a 64-match series on new seeds (last 4 live at the venue, count the same); the SERIES MEAN alone decides finalist rankings; earlier submissions break all ties; organizers may adjust match counts BEFORE the final starts, never after; <32 teams -> all play qualifying; <=16 -> all play the series; expert house bots fill empty slots; non-finalists rank below finalists; standings hidden until the last match ends. [S004 L31]
- Baseline 1.15 (starter Python bot). Live frontier (2026-11-21): 168 teams; best visible 5.58 (A-bot LLC 1 sub; scorpion 2 subs), then 5.42, 5.33, 5.31; theoretical max 15.0. [S004 snapshot; volatile]

## H. Game-mechanics sections relevant to later design

Coordinates/units/geometry: meters, seconds, radians; x east, y north, z up; heights relative to ground at map origin (lat 40.0005, lon -83.0165); yaw from +x CCW (0 east, pi/2 north), pitch up-positive; direction vector [cos(pitch)cos(yaw), cos(pitch)sin(yaw), sin(pitch)]; mech = vertical cylinder radius 2.5 m, height 9 m (pos = feet); center of mass +4.5; eyes +8; gun muzzle +7; mortar tube +9.5 (height + 0.5); shot origin radius + 0.5 = 3.0 m along aim (less if a wall is closer); NPC radius 1.8, height 3.5. [S007 §5]
All numbers above are DEFAULTS — the live values live in hello.config and "balance changes between matches" (read config, do not hard-code). [S007 §7]
No policy design here (P07 scope).
