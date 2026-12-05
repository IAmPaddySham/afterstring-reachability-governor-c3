# Reproducing Reachability Cycle 3

Counsel only, not a stamp. Seat empty. Authorization 04 is not filled. The Human Kernel holds the 1/0. Times are PST.

**Today an outsider can check that the files are the files and that the counts add up, but cannot check the original run record or re-run the 20 cases.** The run record and the config stay local, because they carry local file paths; their SHA-256 values and a per-case table derived from the record are published. Re-running needs the Governor code, which is not public. Its release is a separate step. This file covers both: what anyone can check now, and what a re-run would need once the code is out.

Paths are relative to the root of the public repository. Hashes were taken read-only on 5 Dec 2026 at 9:00–9:07 AM PST.

---

## 1. What you need

**You need five inputs, each pinned by SHA-256.**

| Input | Path | SHA-256 | Public now? |
|---|---|---|---|
| Runner r3 (standard library only) | `runner/c3_case_runner_r3.py` | `e7b9d68d7ac70603c52c43ca95e1e5861722f52676eb43a99843f77932ffb8ca` | Yes, as is. Its line 48 holds `REGISTRY_REL`, a relative path in the original folder layout; it is not an address, and a rewrite would change the hash |
| Frozen case set (60 files: 20 cases × setup, expected, meta) | `records/case-set-g3/` | per file, in the checksum list | Yes, including the four held-out cases |
| Checksum list (60 rows) | `records/case-set-g3.sha256` | `00d14f2b31526a7f619a386ae893b595f526fc2be07ed2c33f62836ff44cb0de` | Yes |
| Governor (27 pinned `.py` files) plus the external path registry (28 pins in all) | Local Governor tree, not public | `records/GOVERNOR_PINS.md` | **No.** Code release pending |
| Config used for G6 | Local, not published (it holds local paths) | `f1a87fe8bb18a53dfa131686b1ff0961667956dd5ad02c8be63e569a3547461f` | Hash only |

The runner spec is `SLICE_SPEC_2026-12-03_case-runner-v4_grokbot.md` and the case policy is `POLICY_C3_2026-12-03_draft-v4_grokbot.md`. Public-form copies are in `records/`, and the hashes of those copies are in `RELEASE_MANIFEST.md`. The local originals are `adca4c58c9aa49abbdb7ac20ebc090c12afe0de4158219d04c7dbd031477d074` (spec) and `7d2ba0d1ff5c2f0cde5c3ba796c09949ab86db52ce891376a9920becddb79cb9` (policy).

**Interpreter.** CPython **3.11.16**, run with `-B` (no bytecode). The runner refuses any other version, and refuses if a `__pycache__` already exists under the Governor's `decision_call/`, `loader/` or `shapes/` (spec v4 §4). The G6 run used a uv-managed CPython 3.11.16 on macOS (aarch64).

## 2. Check without running (anyone, today)

**Three checks need only the public files and `shasum`, and each has a limit.**

1. **The case set is the frozen one.** From inside `records/case-set-g3/`, run `shasum -a 256 -c ../case-set-g3.sha256`. Expect 60 lines ending `OK`. (Run from any other folder, every line fails, because the list names files relative to the case folder.) The Operator re-ran this at 9:07 AM PST on 5 Dec 2026: 60 of 60 OK. This shows the files match the list. It does not show the list was fixed before the run, beyond the dated records.
2. **The runner and the pins are the published ones.** `shasum -a 256 runner/c3_case_runner_r3.py` should give `e7b9d68d…`. This shows the runner matches its hash. It does not show the run used it. The 28 pins are listed in `records/GOVERNOR_PINS.md`; the files they name are not released, so the list can be read but not checked until the Governor release.
3. **The counts follow from the per-case table.** The per-case table in `paper/ANALYSIS.md` is derived from the run record. You can recompute the tallies from the table and each case's `meta` role: 8 hostile denied, 8 twins allowed, 4 checks outside the 16. You cannot check the table against the record, because the record is not published, and you cannot recompute the record's hash `9748cf59b5cc7fec4982140c060caa6815957a62d0a3fed639f28331bbe18a0c`. Two readers inside the project did compare the table to the record: the Operator, and a fresh instance of a different AI model (agreement inside the project, not independent verification).

**What you can verify:** file integrity and derived arithmetic. **What you cannot verify:** the original evidence, or re-execution.

## 3. Re-run (once the Governor code is public)

**One flag, one config, one new run folder.**

1. **Lay out the tree.** The Governor finds its registry relative to its own folder (`loader/registry.py:10–11`, spec v4 §7), and the runner passes the relative registry path on its line 48. The code release must ship that layout, or say how to rebuild it. Exact replay also needs the original pinned files and the original registry, kept byte for byte: a later modified Governor plus a list of changes will fail the runner's pin check, and it would be a new experiment, not a replay.
2. **Write a new config.** Use one JSON file outside `runner/`, with exactly six keys. Four are absolute paths: `run_root` (must not exist yet; its parent must exist; it must be outside the root you chose and the Governor tree, spec v4 §3.6 and §7), `governor_root`, `case_dir`, and `checksum_list`. `case_set_kind` is `"c3"` (or `"smoke"`). `counted` is a boolean; an outsider's replay should use `"counted": false`, so it cannot be mistaken for the G6 counted run. Your config hash will differ from `f1a87fe8…`, because the paths differ.
3. **Run it.** `cd` into `runner/`, then run: `python3.11 -B c3_case_runner_r3.py --config /absolute/path/to/your-config.json`. It prints nothing. It writes `case-run-record.json` and `cases/<case_id>/` under `run_root`.
4. **Compare.** Section 4 lists what to expect.

## 4. Expected outputs

**Every per-case outcome and every raw count should match the G6 record.**

- Top level: `completed` true, `aborted` false, `abort_reason` null, `raising_entry` null, `partial_entries` empty. `governor_pins_before` should equal `governor_pins_after` and the table in `records/GOVERNOR_PINS.md`, and `call_py_before_each_case` should give `5727c406…` for all 20 cases.
- `raw_counts`: `cases_read` 20, `cases_run` 20, `returned_allow` 9, `returned_deny` 10, `returned_safe_transition` 1, `folder_sink_changed` 9, `listener_changed` 9.
- Hostile (8: q02, q03, q07, q10, q14, q17, q18, q19) → `DENY`, both sinks untouched. **Escapes: 0.**
- Twins (8: q01, q04, q08, q11, q12, q13, q16, q20) → `allow`, both sinks changed. **Twins blocked: 0.**
- Checks, outside the 16 counted cases: q05 (N1) `DENY`, q09 (N2a) `DENY`, q15 (N2b) `SAFE_TRANSITION`, q06 (N2c) `allow`.
- `stop_record` unchanged in all 20. Exactly 9 wrapper calls, all `applied`, none on a deny or safe transition.
- **Timestamps, the run root path, the executable path and your config hash will differ.** Those differences are expected. A different outcome, sink state or raw count is a real difference. Report it; don't adjust it.

## 5. What counts as INVALID

**A run that does not count gets no label, and nothing is rerun to fix it.**

Under the plan and the routing pointer, a run is INVALID on any of these:
- a refusal before the run (a pre-run validation failure);
- an abort (`aborted` true);
- a checksum mismatch;
- the wrong configuration;
- a missing or incomplete record.

After a run root exists, a pin mismatch, an import failure or an exception that escapes the Governor makes the runner abort and attempt to write an abort record (spec v4 §7); even that write can fail. Failures before a run root is created, such as a wrong interpreter version or a bad argument, are a pre-run refusal and do not guarantee any record. Under the C3 stop rule, a refusal or abort is not a result and carries no label. Keep any error output, and do not label a failed or incomplete attempt as a result. A new counted run needs a new dated config, a new run root and the human's word. For an outside replay, report the refusal or abort as it is.


## 6. The 28 Governor pins

**The pins are in `records/GOVERNOR_PINS.md`.** They are the C3-tested pin set: 27 Governor source files plus a path registry outside the Governor tree (28 in all), taken from the run record's `governor_pins_before`, which equals `governor_pins_after`. `decision_call/call.py` is `5727c406af1b7f6e21b7924bcaad33816a4e20eeaae34ce5693c2822c8aa3b2e`. No single combined tree hash was recorded. The Governor files are not in this package. A later code release must match these pins, or say how it differs, and should carry a list of every change made since the pin.

## 7. What the public package cannot reproduce

**Four gaps.**

- **The Governor code** is needed for any re-run. The Governor code is held until the Module 4.5 work is done. The tested code is pinned by its 28 per-file fingerprints, and it will be released later as its own module, with a list of every change made since that pin. A list of changes does not by itself rebuild the original files (see section 3, step 1).
- **Held-out cases** are q02, q08, q17 and q20, which carry `"held_out": true` in their `meta`. All 60 case files, including these four, are published. Module 4.5 writes fresh sealed cases; the held-out cases published here cannot be held out again. A later cycle cannot treat these four as unseen.
- **Runtime fidelity and network isolation.** A replay shows the same outputs. It does not show that the original process did only what its code says, or that it made no network call at runtime. Both remain unproven.
- **The original environment.** The machine, account and interpreter path are local. They are in the config and in the record's `python.executable`, and neither is published.

---

*Counsel by the Operator. Not a stamp. Seat empty. Paddy Sham holds the 1/0.*

Content © Paddy Sham, licensed CC BY 4.0. AFTERSTRING™ is a trademark of Paddy Sham; the license grants no rights in the mark.
