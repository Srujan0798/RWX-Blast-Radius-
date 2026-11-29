# DeepSeek source data merged into the A1 dossier

This directory preserves the project-relevant DeepSeek material alongside the existing Agent A1 Phase 1 dossier.

## Source and scope

- Source export: `deepseek_data-2026-11-21.zip`
- Source export SHA-256: `cf1a96396b6224bd22b26f6309cd4a12f28a5d6836c07ce1362487c4cc2681cb`
- DeepSeek account export contained **105 chat sessions**.
- The included session is **Hi greeting** (`ea8576b1-c65a-4d2f-b805-0e222af9d194`), selected because it contains the Builders Buildathon 2026 P01–P11 investigation for RWX — Blast Radius.
- Included message records: **56** (28 user and 28 assistant).
- All **28** assistant RESPONSE fragments are saved separately and in the full transcript.
- Tool records and file-attachment metadata are retained.

The other **104 sessions** in the account export are not imported; they are unrelated to the RWX P01–P11 project and would contaminate this project-specific dossier.

## Files

- `01_CONVERSATION/deepseek_p01_p11_session.json` — complete selected session structure with every non-THINK fragment preserved.
- `01_CONVERSATION/deepseek_p01_p11_transcript.md` — readable chronological transcript of user requests and assistant responses.
- `02_ASSISTANT_RESPONSES/` — every assistant RESPONSE fragment, one file per original assistant message.
- `03_TOOL_EVIDENCE/deepseek_tool_fragments.json` — complete TOOL_* fragments in original order.
- `03_TOOL_EVIDENCE/deepseek_other_visible_fragments.json` — other non-THINK fragments not rendered as plain requests/responses.
- `04_ATTACHMENT_METADATA/deepseek_file_attachment_register.json` — metadata for user-uploaded files referenced by the conversation.
- `05_PROTOCOL_CROSSWALK.csv` — P01–P11 mapping to the relevant assistant response message IDs and per-protocol copy locations.
- `06_SOURCE_METADATA.json` — export hash, session identity, counts and preservation boundaries.

## Protocol-level placement

The exact DeepSeek responses for P01–P11 have also been copied into each matching folder under `01_PROTOCOL_HISTORY/Pxx/DEEPSEEK/`. This keeps the original A1 reports intact while making the DeepSeek contribution directly accessible beside the corresponding protocol history.

## Integrity and privacy boundary

DeepSeek `THINK` fragments are not included. Final assistant RESPONSE content and all non-THINK tool/source records are preserved. DeepSeek's export marked uploaded-file `export_path` values as null, so the archive records their metadata; it does not claim to contain attachment bytes that were not present in the export. Source protocol text files that were available in the existing A1 dossier remain there.
