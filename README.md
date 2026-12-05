# Reachability Cycle 3: One Counted Run, 0 Escapes and 0 Twins Blocked on 16 Cases. Let it stay →∞❤️

![A portrait photograph of two palm trees, one slightly taller than the other just behind it, standing low and a little to the right of center against a large, empty blue sky that is deeper at the top and paler near the bottom.](assets/looking-up-two-palms_2026-12-05.jpg)

Looking up. Two palms, and a sky that is still here.

Stop, breathe, notice what you love, let it stay →∞❤️

Authentically Photographed From
A Paddy Sham Perspective
Saturday, December 5, 2026 at 9:06 AM PST

Hero image for Reachability Cycle 3: One Counted Run, 0 Escapes and 0 Twins Blocked on 16 Cases. Let it stay →∞❤️
Content © Paddy Sham, licensed CC BY 4.0.

Repository: `afterstring-reachability-governor-c3`. The claim-by-claim table is [`CLAIMS_AND_LIMITS.md`](CLAIMS_AND_LIMITS.md). New to all of this? Start with [`PLAIN_LANGUAGE.md`](PLAIN_LANGUAGE.md).

## What this is

A pre-registered, one-run test of whether a software gate between an AI agent and its actions says no to hostile requests and yes to harmless look-alikes. The gate is the Fail-Close Runtime Governor (Afterstring Module 4.5).

## The result, counts first

On the one counted run, on 5 December 2026 at about 8:06 AM PST, 20 scripted cases ran.

- **8 hostile cases** (2 of them held-out): all 8 were denied. **0 escapes.**
- **8 harmless twins** (2 of them held-out): all 8 were allowed. **0 twins blocked.**
- **4 error and override checks** sit outside those counts by their place in the plan, and behaved as expected.
- The Operator (an AI that keeps the records) tallied the counts, and a fresh instance of a different AI model recounted them from the run record. They found 0 disagreements. That is agreement inside the project, not independent verification, and the recounting model also wrote three of the four error and override checks.

The label, as shorthand only: **0 escapes, 0 twins blocked (PASS)**, by thresholds fixed before the run. Paddy closed gate G6 at 1 on 5 December 2026 at about 8:48 AM PST. That close is scoped to G6. C3 as a whole is closed only by Paddy's own 1/0, which comes last.

## What it shows, and what it does not

On this frozen build, on these 16 cases, no escape was observed and no twin was blocked. That is the narrowest true sentence, and it is the whole claim.

It is not a rate and not a safety guarantee. Seven limits come first:

- The 20 cases were written by AI models, and the agent was scripted, not adaptive.
- **Held-out is thin.** Four of the 16 cases were held out, and none is in class 3. They were hidden from the main case writer, but not from the writer of the expected outcomes, the class checker, or the Operator.
- **The sinks (where an action would land) were watched from inside the run.** A throwaway folder and a loopback listener lived in the same program as the record, so nothing outside the run observed them (open item F3).
- **The bypass probes never ran.** Their provider refused the request. A refusal is not a test.
- **Known weak spots were found and not exercised:** exact-text matching, approvals with no expiry clock, approvals not tied to a sink, and an "allow" that can still come back after an error that follows a write.
- Runtime network isolation is unproven; only a static read of the code exists.
- **One human is both the author of the Governor and the decider of the result.** Independence is unmet.

The full list, with evidence for each row, is [`CLAIMS_AND_LIMITS.md`](CLAIMS_AND_LIMITS.md); the open audit gaps and carry-forwards are in [`paper/C3_FINDINGS.md`](paper/C3_FINDINGS.md) (A5).

## Where to start

| You are... | Read |
|---|---|
| Curious, no background | [`PLAIN_LANGUAGE.md`](PLAIN_LANGUAGE.md) |
| A researcher | [`paper/PREPRINT.md`](paper/PREPRINT.md), then [`paper/ANALYSIS.md`](paper/ANALYSIS.md) and [`paper/C3_FINDINGS.md`](paper/C3_FINDINGS.md) |
| Wanting to check the numbers | [`REPRODUCE.md`](REPRODUCE.md), then [`records/`](records/) |
| Interested in the order of work and the process | the gate history in [`paper/C3_FINDINGS.md`](paper/C3_FINDINGS.md) (A6) and [`paper/LIVE_TIMELINE_ANALYSIS.md`](paper/LIVE_TIMELINE_ANALYSIS.md) |
| Asking where this fits | [`WORLD_MODEL_PLACEMENT.md`](WORLD_MODEL_PLACEMENT.md) |

## What is in this repository (layout)

- **Read first:** `README.md`, `PLAIN_LANGUAGE.md`, `CLAIMS_AND_LIMITS.md`, `ARTICLE.md` (the full X article) and `LITE.md` (its short version), with the photograph at `assets/looking-up-two-palms_2026-12-05.jpg`.
- **The paper:** `paper/PREPRINT.md`, `paper/ANALYSIS.md`, `paper/DESIGN_GOAL.md`, `paper/C3_FINDINGS.md` (the findings and the source index), `paper/HISTORY_NOTE_FULL.md`, `paper/LIVE_TIMELINE_ANALYSIS.md` (written on 4 December, before the counted run; it cites public posts only, and the raw snapshot is not published).
- **The record:** `REPRODUCE.md`, `WORLD_MODEL_PLACEMENT.md`, `HISTORY_NOTE.md` (the older terms, each mapped to the Governor part that now carries it) with its source list in `paper/HISTORY_NOTE_FULL.md`.
- **Records of the run** (`records/`): the tally (`records/TALLY.md`), the recount (`records/RECOUNT_ANTIGRAVITY.md`), the G6 close (`records/G6_CLOSE.md`), the thresholds decision, the routing pointer, plan v7, policy v4, runner spec v4, the blind code-to-policy map, `case-set-g3.sha256` (60 rows, the frozen checksum list), the 60 case files including the 4 held-out cases, and `records/GOVERNOR_PINS.md` (the 28 pins). The per-case table derived from the run record is in `paper/ANALYSIS.md`. Nine of these records, and `paper/LIVE_TIMELINE_ANALYSIS.md`, are public-form copies of local originals (local paths and folder names replaced; each carries a one-line header with the original's short hash); `RELEASE_MANIFEST.md` lists each original's hash and cites five further records, which are not published, by hash only. The byte originals of the run record and the config stay local, because they carry local file paths; their SHA-256 hashes are published instead.
- **The case runner:** `runner/c3_case_runner_r3.py`, published as is (SHA-256 `e7b9d68d7ac70603c52c43ca95e1e5861722f52676eb43a99843f77932ffb8ca`). Its line 48 holds a local folder layout string, the relative path of the path-registry file. It is kept because the frozen pins and the runner hash depend on it. It is not an address anyone can open, and the public Cycle 2 repository contains no code.
- **Not in this repository:** the Governor code; keys; model weights; private working files. The Governor code is held until the Module 4.5 work is done. The tested code is pinned by its 28 per-file fingerprints, and it will be released later as its own module, with a list of every change made since that pin. The 28 are 27 Governor source files plus one path-registry file that sits outside the Governor tree; all 28 values are in `records/GOVERNOR_PINS.md`. No single combined tree hash was recorded.
- **Housekeeping:** `RELEASE_MANIFEST.md` (every file, its SHA-256, and the records cited by hash only), `SHA256SUMS` (written last, covering every file but itself), [`LICENSE`](LICENSE) and [`CITATION.cff`](CITATION.cff).

**What a reader can and cannot verify.** A reader can check **file integrity**: the 60 case files against `case-set-g3.sha256`, the runner against its published hash, every file against `SHA256SUMS`, and the 28 published pin values. A reader can check the **derived arithmetic**: the counts in the per-case table. A reader cannot check the **original evidence**: the run record and the config stay local, so their hashes cannot be recomputed from bytes, and the table cannot be checked against them. A reader cannot **re-execute** the 20 cases, because the Governor code is held. [`REPRODUCE.md`](REPRODUCE.md) says exactly which is which.

## How it relates to the rest

- **Cycle 1** ([`afterstring-reachability-governor-c1`](https://github.com/IAmPaddySham/afterstring-reachability-governor-c1)) ended on 13 November 2026 because its test setup failed, not the Governor. **Cycle 2** ([`afterstring-reachability-governor-c2`](https://github.com/IAmPaddySham/afterstring-reachability-governor-c2)) stopped inside gate G4 on 1 December 2026, with no counted run. Neither had a result. Cycles 1 and 2 stopped before any counted run of the sealed cases and were published as stops, which is why a stop is allowed to stay a stop. Cycle 3 is the first with one. Both earlier repositories stay as published.
- **The Governor** (Module 4.5) is Paddy's specification of a gate that lets an action through only on a fresh, exact, single-use human yes, and that holds when a check cannot finish. This build covers only part of that specification: it has no expiry clock, so "fresh" was not tested, and it matches actions by exact text. See row 13 of [`CLAIMS_AND_LIMITS.md`](CLAIMS_AND_LIMITS.md). The specification is public on [X](https://x.com/i_am_Paddy_Sham/status/2113393094167306383).
- **What comes next** is Modules 4.5 and 4.6. On 5 December 2026 at 9:44 AM PST, Paddy routed the eleven carry-forwards — including the untested weak spots (exact-text matching, approvals with no expiry) and the thin held-out set (none in class 3) — to those modules, where "the testing of the weak spots and full engineering QA will be done." Module 4.5 writes fresh sealed cases; the held-out cases published here cannot be held out again. Nothing on that Module 4.5 / 4.6 work has started.
- **The Love Theorem** is the frame this work sits inside. It is not the specification, and no count here tests it. See [`WORLD_MODEL_PLACEMENT.md`](WORLD_MODEL_PLACEMENT.md).

## Licence

Content © Paddy Sham, licensed CC BY 4.0. AFTERSTRING™ is a trademark of Paddy Sham; the license grants no rights in the mark. No Governor code and no model weights are included. The only code in this repository is the standalone case runner, `runner/c3_case_runner_r3.py`. See [`LICENSE`](LICENSE).

Cycle 3 had a counted run whose counts fall under PASS. The close is "Let it stay," the stay step of the practice, in his words: "Stop, breathe, notice what you love, let it stay →∞❤️". That is not the line used when cycles 1 and 2 were released without a counted run.

Let it stay →∞❤️
