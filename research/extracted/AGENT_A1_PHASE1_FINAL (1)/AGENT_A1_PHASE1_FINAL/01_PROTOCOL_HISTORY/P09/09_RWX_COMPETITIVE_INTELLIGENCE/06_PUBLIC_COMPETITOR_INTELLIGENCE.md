# RWX Blast Radius — Public Competitor Intelligence

**Evidence Type:** [PUBLICLY DOCUMENTED] / [INFERRED] / [UNKNOWN]
**Date:** 2026-11-21

---

## 1. Investigation Scope and Limitations

### What Was Investigated
- Official leaderboard team names and scores
- Publicly visible team identifiers
- Chat messages mentioning Blast Radius or general approaches
- Public GitHub repositories (none found for Blast Radius competitors via leaderboard names alone)

### What Was NOT Investigated (Per Protocol)
- Private repositories
- Authentication-required pages
- Non-public team communications
- Platform vulnerability exploitation
- Code copying from other teams

### Key Limitation
Team names on the leaderboard (e.g., "fortnite pirate token", "1212", "ND") do not directly map to public GitHub repositories or technical write-ups. Without additional identifying information, we cannot inspect competitors' actual implementations.

---

## 2. Team "1212" (Current #1, 136.1s)

**Publicly known:**
- Team identifier: "01 1212" (display rank 47 on page, actual rank 1 by score)
- Score: 136.1s (best known)
- Also competing in: CAD De-ID (rank #1 with 539 checks passed)

**Inferred:**
- Multi-track competitor with strong performance across tracks
- Likely has significant compute resources and/or strong engineering
- Score improved from previous best (was not leading in earlier snapshots)

**Confidence:** LOW for technical approach — no public technical information available.

---

## 3. Team "fortnite pirate token" (Current #2, 138.1s)

**Publicly known:**
- Team identifier: "02 fortnite pirate token"
- Score: 138.1s
- Was previously the best-known score (138.1s) before being overtaken by 1212

**Inferred:**
- Consistent top performer
- Score has not improved since earlier snapshot (still 138.1s)
- May have reached a local optimum or shifted focus to other tracks

**Confidence:** LOW for technical approach.

---

## 4. Team "67" (Current #4, 151.4s)

**Publicly known:**
- Team identifier: "04 67"
- Score: 151.4s in Blast Radius
- Also #1 in Shopping Sessions (0.48s) and #2 in CAD De-ID (760 checks)

**Inferred:**
- The most dominant team across all tracks
- Has the resources and skill to compete at the highest level in multiple domains
- Shopping Sessions score (0.48s) is extraordinary — suggests exceptional optimization skill
- Blast Radius score (151.4s) is competitive but not elite — may indicate different prioritization

**Chat Intelligence:**
Multiple chat messages reference "67" with admiration and concern:
- "67 themselves has infiltrated the shopping sessions track"
- "67 is very tough"
- "67 defo has a data center by himself"
- "67 insane aura"
- "67 shld highkey be president"

**Confidence:** LOW for technical approach, but HIGH for competitive threat assessment.

---

## 5. Team "ND" (Current #3, 146.3s)

**Publicly known:**
- Team identifier: "03 ND"
- Score: 146.3s
- Also competing in CAD De-ID (rank #3, 586 checks)

**Inferred:**
- Multi-track competitor
- Strong Blast Radius performance (top 3)
- Consistent across tracks

**Confidence:** LOW for technical approach.

---

## 6. Chat Intelligence (General)

### Relevant Chat Messages (from leaderboard page)

**On AI tools and compute:**
- "im using vastai for it and it probably would be hard without it cuz internet speeds" — ChopinBlock314 (likely team 67)
- "its a vps" — ChopinBlock314 (in response to GPU questions)
- "i have claude unlimited entreprise version and I have created multiple accounts and given full acesss to submit" — GalileoPro200
- "i have unlimited accounts because they are all stolen accounds rotating on my chinese open router" — MendelPeas3285 (likely joke/sarcasm)

**On competition dynamics:**
- "Havent seen top 5 move in hours" — AlexTheGreat7164
- "bro why is nobody in CAD and Shopping even trying to compete with 67" — AlexTheGreat7164
- "67 when are u gonna start working on blast radius" — AlexTheGreat7164

**On Blast Radius specifically:**
- "any findings for blast radius" — FigNewton200
- "for the blast one you can submit a failing job on purpose and get logs. I need to figure out how to use that in a useful way obviously" — ChopinBlock314 (this is about Shopping Sessions, not Blast Radius — the message was misattributed in context)

### Chat Intelligence Assessment

**Value for Blast Radius:** LOW. Most chat discussion is about Shopping Sessions, Mech Royale, and general banter. Very little technical discussion about Blast Radius approaches.

**One relevant insight:** The observation that "you can submit a failing job on purpose and get logs" applies to tracks that show error details. For Blast Radius, the rules state: "With your score you are told each run's simulated seconds, CPU seconds, and how many commits missed, never which." So deliberate failure submission is less informative for Blast Radius than for Shopping Sessions.

---

## 7. Public Repository Search

**Method:** Team names from the leaderboard were checked for potential GitHub repository matches.

**Results:**
- No direct matches found between leaderboard team names and public Blast Radius repositories
- This is expected: teams are not required to make their repositories easily discoverable from their team names
- The rules require public repositories, but do not require them to be named after the team

**Limitation:** Without knowing the actual GitHub usernames or repository names, we cannot inspect competitors' code. This is appropriate — we should not attempt to de-anonymize competitors.

---

## 8. Technical Approach Inferences (Low Confidence)

Based on scores alone, we can make weak inferences about approach sophistication:

### Elite Tier (< 155s): Likely Multi-Layer Static Analysis
Teams scoring below 155s have likely:
- Built coverage maps at build time
- Built import dependency graphs
- Implemented efficient worker scheduling
- Achieved zero or near-zero misses

### Competitive Tier (155s–175s): Likely Single-Layer or Basic Multi-Layer
Teams in this range may have:
- Import graph only (missing coverage-based dependencies)
- Or coverage map only (missing import-based dependencies)
- Or suboptimal worker scheduling
- Or occasional misses

### Lower Tier (> 175s): Likely Simple Approaches
Teams above 175s may have:
- File-name matching only
- Or running all tests for all commits
- Or high miss rates
- Or excessive CPU overhead

**Confidence:** VERY LOW — these are speculative inferences based solely on score ranges. Many factors could produce similar scores.

---

## 9. Summary of Public Intelligence Gaps

| Information | Availability | Confidence |
|---|---|---|
| Team identities | Partial (chat handles) | MEDIUM |
| Technical approaches | None publicly documented | VERY LOW |
| Repository inspection | Not possible without names | N/A |
| Score trajectories | Not visible | N/A |
| Miss counts | Not visible | N/A |
| CPU breakdown | Not visible | N/A |
| Submission counts | Not visible | N/A |
| Algorithm details | Not visible | N/A |

**Conclusion:** Public competitor intelligence for Blast Radius is extremely limited. The leaderboard shows scores but reveals nothing about methodology. Chat discussions contain minimal Blast Radius-specific technical content. Our competitive strategy must be based on first principles and academic research rather than competitor imitation.
