# Hardware & Compute Plan (MacBook Pro M4 Pro -> linux/amd64)

- **Local Machine:** M4 Pro, 24 GB unified memory, 512 GB SSD, ARM64 (`ASSUMPTION` per user spec).
- **Concurrency Budget:** Cap local parallel Docker/pytest runs to `<= 4` workers (~8–12 GB RAM) while leaving headroom for macOS + Claude Code/Headroom.
- **Cross-Architecture Parity:** Build with `docker buildx build --platform linux/amd64`. ARM64 timings are **not** authoritative for x86_64 CPU seconds; validate final CPU budget on the official scorer (or an x86_64 cloud VM if needed).
- **Repo Budget:** Keep committed precomputed maps `< 5 MB` compressed (`<= 20 MB` total repo limit).
