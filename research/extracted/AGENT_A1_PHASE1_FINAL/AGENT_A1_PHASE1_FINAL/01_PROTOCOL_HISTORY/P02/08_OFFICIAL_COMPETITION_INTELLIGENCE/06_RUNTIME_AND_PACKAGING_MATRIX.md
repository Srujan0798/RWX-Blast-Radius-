# Runtime & Packaging Matrix (`SRC-02`, `SRC-03`, `SRC-04`)

- **Architecture:** All three tracks require `linux/amd64` Dockerfiles at repo root.
- **User & Permissions:** Blast Radius (`nobody`), Shopping Sessions (`uid 1000`), Mech Royale (`uid 65534` — must install packages system-wide).
- **Stdout Caps:** Blast Radius (`<= 2 MB`, JSONL only), Shopping Sessions (`<= 50 MB`, logs to stderr), Mech Royale (JSONL actions only, logs to stderr).
- **Repo Retention:** All submitted commits must remain in the public GitHub repository until final results are published; missing/unfetchable commits score nothing.
