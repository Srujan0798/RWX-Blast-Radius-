# IR-012 Mech Royale kit contents — VERIFIED FACT

Kit files: protocol.md, mechfight.schema.json, arena/v2 (world.json, terrain.i16), Python and TypeScript wrappers and examples, Dockerfiles, check/check.py, check/stream.jsonl.gz (a recorded stream of 300 observations).

- check.py "is not a simulation. The observations do not react to your actions." (protocol.md §1)
- **There is no local match simulator.** Play-quality feedback comes only from server submissions (4/h, 48 matches each) or from a simulator we build ourselves from protocol.md §7–§10.
- Game rules are rich: 3D movement with jets and ledges, four weapons with a counter triangle, NPC drones, crates, loot, supply drops, vision cones, sound bearings with 7° noise, a six-phase zone, and cube upgrades.
- Implication (TECHNICAL HYPOTHESIS): iteration speed is bounded by the server, at most ~120 evaluations before the cutoff. A self-built approximate simulator is the main lever, and also the main time sink.
