# Resource and Integration Risk Register

| ID | Risk | Probability | Impact | Detection | Mitigation |
|---|---|---|---|---|---|
| P04-R01 | Repository name maps to wrong similarly named GitHub project | Medium | High | Owner/name/description mismatch to supplied image | Record exact canonical URL and identity confidence; hold installation pending confirmation |
| P04-R02 | Skills are assumed installed because listed in screenshot | High | High | Agent cannot invoke skill or host does not list it | Treat all as public/unaudited until local installation check |
| P04-R03 | Overlapping skills/harnesses inject conflicting instructions | High | Medium | Model follows conflicting process, repeated tool calls | Activate one at a time; disable duplicate always-on rules |
| P04-R04 | Harness framework migration consumes deadline | Medium | High | More time spent configuring than coding/testing | Keep existing primary IDE; add only missing function |
| P04-R05 | Graphify/Understand Anything creates false or incomplete graph | Medium | Critical | Dynamic imports/calls absent; tests fail unseen structures | Compare to source/manual samples; unknown edges trigger broader test selection |
| P04-R06 | Coverage map mistaken for a complete semantic dependency proof | High | Critical | Changed code not covered by a test due to dynamic/unexercised paths | Treat coverage as observed execution, combine independent static signals and conservative fallbacks |
| P04-R07 | Baseline-map technique crosses prohibited patch-answer boundary | Medium | Critical | Data artifact includes change→failure outcomes | Record derivation provenance; exclude patch and answer mapping; fairness review before use |
| P04-R08 | More workers lower makespan but raise worker overhead and CPU | High | High | Score rises at high worker count | Sweep worker count with exact scorer; 8 is cap, not target |
| P04-R09 | More test selection avoids misses but increases simulated CI cost | High | Critical | False-positive test selection inflates makespan | Quantify recall/cost frontier; prioritize zero misses given 300s penalty |
| P04-R10 | Apple ARM64/QEMU run produces misleading timing | High | High | Large local/remote timing difference | Native Linux/amd64 runner and official scorer for final performance claims |
| P04-R11 | Docker caches/worktrees exhaust 512GB | Medium | Medium | Disk pressure, failed image build | Track image/cache/worktree size; retain known-good reproducibility artifacts only |
| P04-R12 | Local agents compete for 24GB unified memory | Medium | Medium | Swap, slow IDE/test jobs | Remote model inference; bounded local jobs; monitor pressure |
| P04-R13 | External API credentials or memory plugin leak private context | Medium | High | Secret/config appears in logs or repo | Redact secrets; least privilege; no keys in artifacts; git-backed records |
| P04-R14 | Public research tool output is stale/unauthenticated | Medium | Medium | Outdated repo, login-only source, untrusted posts | Prefer official repository/docs; timestamp; label community claims |
| P04-R15 | Third-party skill/tool license is incompatible with MIT/public release | Medium | High | Copied source or license not reviewed | Skills are developer instructions by default; license audit before copying any code/assets |
| P04-R16 | Runtime depends on network, GUI, plugin or model provider | Low if boundary followed | Critical | Offline container fails | Product dependency audit + network-disabled execution test |
| P04-R17 | P04 blueprint overstates a potential benefit before measurement | Medium | High | Claims written as proven performance | Label expected benefits as hypotheses; require experiment IDs in Phase 2 |
| P04-R18 | Context compression discards exact constraints, file paths or test details | Medium | High | Agent misses requirement after summarization | Preserve raw specs and link exact source; compression only for derived summaries |
