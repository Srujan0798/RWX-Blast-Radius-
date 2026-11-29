# 17 — Unresolved Questions

## Official/permission questions
1. Are static AST/symbol/name graphs built solely from pinned baseline source explicitly allowed as build-time maps?
2. Is per-test dynamic coverage context via pytest-cov allowed as a `coverage map`?
3. Is a baseline runtime accessed-name map permitted, or does it exceed the named map categories?
4. Are dynamically observed import traces allowed?
5. Can generated static dependency artifacts be stored as plain files in the ≤20 MB repo, and are there any additional constraints beyond no patch-answer lookup?

## Technical questions for Phase 2
6. What Python version and exact dependencies are available in the official image?
7. Can test-specific coverage be generated within the 10-minute build budget?
8. What is sqlglot baseline test suite runtime under build resources?
9. What is the actual total test count and file distribution?
10. Which fixture relationships are static, autouse or dynamically requested?
11. How common are module-level side effects, registration decorators and shared global state in the pinned repo?
12. How much of the codebase can the standard `ast` module parse without error?
13. What source maps are small enough to fit in the repository under 20 MB?
14. How stable are test durations and per-test coverage over repeat runs?
15. How many sample commits have no failing tests versus code failures?

## Evaluation questions
16. Which sample change types can be held out without training leakage?
17. Are there enough examples per type for meaningful group hold-out?
18. Which fallback scopes most often select the full suite?
19. Does schedule optimization improve score after selector CPU is added?
20. Does the official runtime behave like native amd64 CI or require emulation locally?

## P07 completion note

All questions remain unresolved until authoritative source, organizer response or Phase 2 experiment answers them. P07 does not claim the product was built or tested.
