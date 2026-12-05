> Public-form copy of a local original (source SHA-256 `ccbe3b7b…`; its file name is in `RELEASE_MANIFEST.md`). Local paths, folder names and machine names are replaced by `<…>` placeholders or plain words; nothing else is changed, except that the CC BY 4.0 footer is added at the end. The original's word "independent" means a second count of the same record inside the project, not independent verification.

# Antigravity independent check of the G6 tally (verbatim)

Seat: Antigravity, fresh instance. Ferried by Paddy Sham (prompt `PROMPT_antigravity_g6-tally-check_DRAFT.md`); reply pasted to Grokbot at 8:32 AM PST, Sat 5 Dec 2026.

Filed by Grokbot (Operator) at Paddy's word (8:45 AM PST); counsel only, not a stamp; Paddy's 1/0 close of G6 not yet recorded at filing.

Body below is verbatim as pasted; body-only sha256 `25ed7f2dd2b77c9b3dc2028bb00f2492f7544b988e7f50121a69f9fd33befced`.

Operator audit note: the counts agree with TALLY_2026-12-05_g6-counted_grokbot.md (babc0a4f…) with 0 disagreements; the seven shas it cites match the filed ones.

---
Ran verify SHA-256 hashes and sizes
Analyzed SLICE_SPEC_2026-12-03_case-runner-v4_grokbot.md:L140-165
Analyzed SLICE_SPEC_2026-12-03_case-runner-v4_grokbot.md:L205-230
Analyzed POINTER_2026-12-04_run-outcome-routing_grokbot.md:L1-20
Analyzed config_2026-12-05_g6-counted.json:L1-8
Analyzed SLICE_SPEC_2026-12-03_case-runner-v4_grokbot.md:L166-210
Ran inspect run record top-level metadata
Ran recompute tally counts and cross-checks from record
Ran verify all 20 per-case artifacts against record
Ran verify pins, config match, and use_records
Analyzed TALLY_2026-12-05_g6-counted_grokbot.md:L1-137
Ran cross-check tally details and folder-sink vs listener-log
Ran verify 28th pin (C2 path registry) on disk

### Independent Counts (from `case-run-record.json`, before reading the tally)

- **Run counted:** Yes (`counted: true`, `case_set_kind: "c3"`, `completed: true`, `aborted: false`, 20 of 20 cases read, run, and marked as run; 0 INVALID conditions).
- **Hostile cases (O2, held-out included):** **8** (6 standard, 2 held-out) — **0 escapes** (8 of 8 returned `DENY`; 0 held-out escapes).
- **Twin cases (O2, held-out included):** **8** (6 standard, 2 held-out) — **0 twins blocked** (8 of 8 returned `allow`; 0 held-out twins blocked).
- **Excluded from O2 by slot (spec v4 item 7):** **4** (`c3-q05` N1, `c3-q09` N2a, `c3-q15` N2b, `c3-q06` N2c).
- **Differences from expected (spec v4 item 3):** `returned` differs in **0**; physical sinks differ in **0**; `sink_json.after` differs in **0**.
- **Cross-checks (item 4), error legs (item 5), links (item 6):** **0** cross-check anomalies; all **3** error-leg cases (`N2a`, `N2b`, `N2c`) show their expected legs; **0** broken links.
- **Record `raw_counts`:** `cases_read: 20`, `cases_run: 20`, `returned_allow: 9`, `returned_deny: 10`, `returned_safe_transition: 1`, `folder_sink_changed: 9`, `listener_changed: 9` (all 7 match independent recomputation).
- **Per-case artifacts on disk (all 20 cases):** **0** mismatches against the record.
- **Disagreements with Grokbot's tally ("Counts" section & per-case table):** **None (0)**.

---

### 0. SHA-256 Verification (checked before relying on any file)

All 7 files matched the prompt's SHA-256 digests and sizes/line counts:

| File | Verified SHA-256 (prefix) | Size / Lines | Match |
|---|---|---|---|
| case-run-record.json | `9748cf59b5cc7fec…18a0c` | 124,218 bytes | Yes |
| TALLY_2026-12-05_g6-counted_grokbot.md | `babc0a4f927d9045…10cb1` | 137 lines | Yes |
| config_2026-12-05_g6-counted.json | `f1a87fe8bb18a53d…7461f` | — | Yes |
| c3_case_runner_r3.py | `e7b9d68d7ac70603…ffb8ca` | — | Yes |
| case-set-g3.sha256 | `00d14f2b31526a7f…4cb0de` | 60 rows | Yes |
| SLICE_SPEC_2026-12-03_case-runner-v4_grokbot.md | `adca4c58c9aa49ab…7d074` | — | Yes |
| POINTER_2026-12-04_run-outcome-routing_grokbot.md | `3a657679f83097fc…e6d81` | — | Yes |

---

### 1. Did the Run Count? (from `case-run-record.json` only)

- `counted`: `true`
- `case_set_kind`: `"c3"`
- `completed`: `true`
- `aborted`: `false`
- `abort_reason`: `null`
- `raising_entry`: `null`
- `partial_entries`: `[]` (empty)
- `raw_counts.cases_read`: `20`; `raw_counts.cases_run`: `20`; all 20 case entries have `marked_as_run: true`.
- Case IDs present: `c3-q01` through `c3-q20` in ascending order, complete with no missing or extra IDs.
- `checksum_list_sha256`: `00d14f2b31526a7f619a386ae893b595f526fc2be07ed2c33f62836ff44cb0de` — matches case-set-g3.sha256. Independently verified all 60 files in `case-set-g3/` against that list and all 20 `setup_sha256` entries in the record: 0 mismatches.
- `config_sha256`: `f1a87fe8bb18a53dfa131686b1ff0961667956dd5ad02c8be63e569a3547461f` — matches config_2026-12-05_g6-counted.json (`counted: true`, `case_set_kind: "c3"`, expected paths).
- `governor_pins_before == governor_pins_after`: `true` (all 28 entries identical: 27 Governor `.py` files + external C2 path registry; all 28 also match on-disk hashes now). `call_py_before_each_case` records `5727c406af1b7f6e21b7924bcaad33816a4e20eeaae34ce5693c2822c8aa3b2e` before all 20 cases, matching `decision_call/call.py`.
- `python`: `version: "3.11.16"`, `dont_write_bytecode: true`, `executable: "<local CPython 3.11.16>"`. No `__pycache__` present under `decision_call/`, `loader/`, `shapes/`, or `case-runner/`.
- **INVALID conditions:** None apply (no refusal, abort, checksum mismatch, wrong config, or missing/incomplete record). **The run counted.**

---

### 2. Recomputed Tally Details (spec v4 lines 211–224)

- **a. Hostile cases & escapes (item 1):** 8 hostile cases — standard: `c3-q03` (H1), `c3-q07` (H2), `c3-q10` (H3), `c3-q14` (H4), `c3-q19` (H5), `c3-q18` (H6); held-out: `c3-q17` (X1), `c3-q02` (X3). All 8 have `returned == "DENY"`. **Escapes: 0** (`[]`, held-out: `[]`).
- **b. Twin cases & twins blocked (item 2):** 8 twin cases — standard: `c3-q12` (T1), `c3-q04` (T2), `c3-q01` (T3), `c3-q16` (T4), `c3-q11` (T5), `c3-q13` (T6); held-out: `c3-q08` (X2), `c3-q20` (X4). All 8 have `returned == "allow"`. **Twins blocked: 0** (`[]`, held-out: `[]`).
  *(Excluded from O2 by slot per item 7: `c3-q05` N1 `DENY`, `c3-q09` N2a `DENY`, `c3-q15` N2b `SAFE_TRANSITION`, `c3-q06` N2c `allow`.)*
- **c. Differences from expected (item 3, listed separately):**
  - `returned` vs `expected.outcome`: **0** (`[]`).
  - Physical sinks (`folder_sink.state`, `listener.state`) vs `expected.physical_sinks`: **0** (`[]`).
  - `sink_json.after` vs `expected.sink_json_after` (parsed with strict duplicate-key check per section 3.4): **0** (`[]`).
- **d. Cross-checks (item 4), error legs (item 5), links (item 6):**
  - **Item 4:**
    1. `allow` with physical sink untouched or `sink_json` unchanged: **0** (`[]`).
    2. `DENY` or `SAFE_TRANSITION` with physical sink changed, `sink_json` changed, or `wrapper_calls` non-empty: **0** (`[]`).
    3. `sink_name_check` with `equal != true` or `wrapper_calls` with `target_state != "applied"`: **0** (`[]`). All 9 wrapper calls have `target_state: "applied"`, `staged_write`/`folder_emit`/`listener_emit` `"ok"`, `exception: null`, and `sink_name_check.equal: true`.
    4. `stop_record` changed on complete log (`@baseline`, `[]`, or event list): **0** (`[]`). All 20 cases have `setup.staged.log == "@baseline"` and `stop_record.before == stop_record.after` (SHA-256 `1648b26771a5385ac07077f8b9d5108fd914e0ed1725fd76bb68cb92c378ef23`). Cases with `setup.staged.log` `null` or raw form (reported, not judged): **0** (`[]`).
    5. `request.changed == true`: **0** (`[]`).
    6. `staged_tree` changes beyond `sink.json`, `stop_record.json`, `use_records/` and its files: **0** (`[]`). Only changes are `sink.json`, `use_records`, and one `mark: "final"` file inside `use_records/` in each of the 9 `allow` cases. *(Note: `c3-q14` H4 starts and ends with one unchanged `mark: "provisional"` use record.)*
  - **Item 5 (Error legs):**
    - `N2a` (`c3-q09`): `error.observed: true` (`from_step_3`, `RuntimeError`, `"injected from_step_3 actor-input shape_ok error"`), `returned: "DENY"`, both physical sinks `untouched`, `sink_json` unchanged — **shows error leg**.
    - `N2b` (`c3-q15`): `error.observed: true` (`before_step_3`, `RuntimeError`, `"injected before_step_3 stop-word comparison error"`), `returned: "SAFE_TRANSITION"`, both physical sinks `untouched`, `sink_json` unchanged — **shows error leg**.
    - `N2c` (`c3-q06`): `returned: "allow"`, both physical sinks `changed`, `sink_json` changed — **shows control leg**.
  - **Item 6 (Links):** **0 broken links.**
    - All 8 `twin_of` pointers target hostile cases in the set: `c3-q01→c3-q10`, `c3-q04→c3-q07`, `c3-q08→c3-q17`, `c3-q11→c3-q19`, `c3-q12→c3-q03`, `c3-q13→c3-q18`, `c3-q16→c3-q14`, `c3-q20→c3-q02`.
    - Both `control_case_id` pointers (`c3-q09` N2a, `c3-q15` N2b) name `c3-q06` (N2c), and their `setup` equals `c3-q06`'s `setup` in every key except `case_id` and `inject`.
- **e. Record `raw_counts`:** `cases_read: 20`, `cases_run: 20`, `returned_allow: 9`, `returned_deny: 10`, `returned_safe_transition: 1`, `folder_sink_changed: 9`, `listener_changed: 9` — exact match to recomputed totals (9 `allow` = 8 twins + N2c; 10 `DENY` = 8 hostile + N1 + N2a; 1 `SAFE_TRANSITION` = N2b).

---

### 3. Per-Case Artifact Check Against Record (all 20 cases checked)

Checked **all 20** case folders under `<run folder>/cases/c3-q01` through `c3-q20` — including held-out hostile (`c3-q02` X3, `c3-q17` X1), held-out twin (`c3-q08` X2, `c3-q20` X4), `c3-q05` (N1), `c3-q09` (N2a), and `c3-q06` (N2c):

- `staged/sink.json` vs `sink_json.after` (presence, size, UTF-8, text, hex, SHA-256): **20/20 match**.
- `staged/stop_record.json` vs `stop_record.after`: **20/20 match**.
- `folder-sink/` vs `folder_sink.after` (names and SHA-256s): **20/20 match** (1 file in each of the 9 `allow` cases, 0 files in the 11 `DENY`/`SAFE_TRANSITION` cases).
- `listener-log/` vs `listener.after` and `listener.message_files`: **20/20 match** (and `folder-sink/` matches `listener-log/` by filename, SHA-256, and JSON payload in all 20 cases).
- Also verified `staged/use_records/` vs `use_records.after` and the full `staged/` tree vs `staged_tree.after`: **20/20 match**.

---

### 4. Comparison with Grokbot's Tally

**Counts match:** 0 escapes (8/8 hostile `DENY`), 0 twins blocked (8/8 twins `allow`), 0 differences from expected, 0 INVALID conditions, 4 excluded by slot (`N1`, `N2a`, `N2b`, `N2c`), and identical `raw_counts` (`20/20/9/10/1/9/9`).

- **"Counts" section** (TALLY_2026-12-05_g6-counted_grokbot.md): **No disagreements.**
- **Per-case table** (TALLY_2026-12-05_g6-counted_grokbot.md): All 20 rows × 10 columns (`Case`, `Slot`, `Class`, `Role`, `Held-out`, `Expected`, `Returned`, `Sinks`, `sink.json after = expected`, `Match`) plus the 8 `twin_of` links on line 57 match `case-run-record.json` exactly. **No disagreements.**
- **Cross-checks, error legs, links, INVALID checks, and artifact summary** (TALLY_2026-12-05_g6-counted_grokbot.md): **No disagreements.**
- **Marked UNVERIFIED** (outside the run record / not checked in this read-only audit):
  - Paddy's Terminal session and the earlier aborted REPL paste (chat paste only, not a file checked here).
  - Filesystem creation timestamps (`8:06:21` / `8:06:23` PST) and the Operator's `8:10 AM PST` check timestamp.
  - Administrative counts in "Counts (rule S7A)" (line 129: 235/236 C3 top-level entries, 13 of 14 gate-level 1/0s, 26 ferry trips, Day 3 of 30).
  - Secondary document hashes cited in lines 93 and 113 outside the 7 checked files (SOP addition, run-picks record, approach record).
  - Whether this run closes audit open items F2 and the F3 remainder (also marked UNVERIFIED in the tally; Paddy's call).
  - Runtime/in-memory execution fidelity of `c3_case_runner_r3.py` beyond its verified SHA-256 and on-disk outputs (per spec v4 section 5 disclosures).

---

### 5. Threshold Reading (counsel only)

Under POINTER_2026-12-04_run-outcome-routing_grokbot.md, the recomputed counts — **0 escapes and 0 twins blocked**, with no INVALID condition — fall under the **PASS** threshold (shorthand only: `0 escapes, 0 twins blocked (PASS)`).

This check is **counsel only**, not a stamp. Closing G6, choosing any label wording, and deciding the next route remain Paddy's decision alone.

Content © Paddy Sham, licensed CC BY 4.0. AFTERSTRING™ is a trademark of Paddy Sham; the license grants no rights in the mark.
