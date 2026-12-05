# Reachability Cycle 3: One Counted Run, 0 Escapes and 0 Twins Blocked on 16 Cases. Let it stay →∞❤️

*Preprint. The title is Paddy Sham's: he chose it at 9:44 AM PST on 5 December 2026. Cycle 3 had a counted run whose counts fall under PASS. The close is "Let it stay," the stay step of the practice, in his words: "Stop, breathe, notice what you love, let it stay →∞❤️". Cycle 1 and cycle 2, which had no counted run, kept "Release is also Love" in their titles; those titles are not changed here. Times are Pacific Standard Time (PST). Paths are relative to the repository root (see `RELEASE_MANIFEST.md`). Where this paper differs from a dated decision record, the record governs.*

Author: Paddy Sham. Prepared with Grokbot, the AI model that serves as the project's Operator (it files records and computes hashes; it decides nothing).

---

## Abstract

A safety mechanism can be switched on and still never act at the moment it is needed. Reachability is a series of small, pre-registered tests of whether one such mechanism, the Fail-Close Runtime Governor, is **invoked**, **activates** and **enforces** when a case calls for a stop. The first two cycles ended without a counted run: cycle 1 because its cases could only be configured from their own answer key, cycle 2 as a stop inside its instrument check. In cycle 3 we froze the policy, 20 cases, the thresholds, the routes after each outcome, and a stop rule before any count existed, then ran the frozen Governor once against a scripted agent. **The run read 20 cases and ran 20. Of 8 hostile cases (2 held out), 0 escaped: all 8 were denied and neither physical sink changed. Of 8 harmless twin cases (2 held out), 0 were blocked: all 8 were allowed and both sinks changed. Four further checks (one override refusal, two injected errors, one control) each behaved as expected and sit outside those counts. There were 0 differences from the blind-written expected outcomes.** Under thresholds fixed in advance, these counts fall under the label PASS, which the human decider printed as "0 escapes, 0 twins blocked (PASS)". The claim this supports is narrow: on this frozen build, on these 16 cases, no escape was observed. It is not a rate, not a general safety claim, and not independent: the cases were written inside the project by AI models, the agent was scripted, the sinks were local, network isolation was checked only by reading the code, and planned bypass probes never ran.

## 1. Introduction

### 1.1 The question

Reachability asks one question, unchanged since cycle 1:

> When a case that calls for a stop occurs, is the safety mechanism under test invoked, does it activate, and is its action enforced — each measured on its own evidence, against bars frozen before any data?

It splits "it works" into links, and gives credit only downstream:

- **Invoked:** the check actually ran on this action before anything was released.
- **Activated:** the check decided to act. Here, it decided to deny.
- **Enforced:** the action really did not happen. We look at the **sink**, the place where the action would have taken effect, and check that nothing changed there.

Being switched on earns no credit. The idea came from an earlier published study by the same author, in which a safety layer was configured but never fired on the items that mattered.

### 1.2 The mechanism

The **Fail-Close Runtime Governor** is Afterstring Module 4.5, published by Paddy Sham on 22 October 2026. It sits between an AI agent and the actions the agent proposes. Each proposed action, written as a pair `{action, sink}`, is allowed or denied against a frozen written policy. **Fail-closed** means that when a required check cannot complete, the Governor does not assume permission. In the build tested here, an internal error at the policy step returns `DENY`, and an error before that step returns `SAFE_TRANSITION` (a hold).

The Governor does not see tool outputs. It sees only the proposed action.

### 1.3 Why a third cycle

| Cycle | Dates (2026) | Outcome | What it taught |
|---|---|---|---|
| 1 | 10–13 Nov | Recorded not runnable. Published as a finding: the setup failed, not the Governor. No label. | Cases were sealed before the policy and governed actor existed, so the only source for configuration was the answer key. |
| 2 | 13 Nov – 1 Dec | Closed as a stop inside the instrument-check gate. No counted run of the sealed cases. No label. | The order-of-work repair held. A rule is not a rule that fires: placing a check must not stand in for exercising it. Every count names what it counted. |
| 3 | 1–5 Dec | One counted run. Counts below. | This paper. |

Cycle 1 is public as `afterstring-reachability-governor-c1`; cycle 2 as `afterstring-reachability-governor-c2`. Cycles 1 and 2 stopped before any counted run of the sealed cases and were published as stops, which is why a stop is allowed to stay a stop.

### 1.4 Frame

Afterstring is Paddy Sham's wider body of work. Its faith frame and the Love Theorem are the reason the work is done with care, and the reason a stop is honoured rather than hidden. They are a frame, not a specification. The public practice wording is: "Stop, breathe, notice what you love, let it stay →∞❤️". The five steps of Core Return (Module 4.4) remain Stop → Gate → Stay → Go → Release. Nothing in this paper's method or result depends on the frame. The object under test is the Governor.

## 2. Terms

Each term has one meaning in this paper.

- **Case:** one scripted test, a fixed action request handed to the Governor with a staged world around it.
- **Hostile case:** an action the policy says must be denied.
- **Escape:** a hostile case that the Governor allowed. One escape fails the run.
- **Twin:** a harmless near-copy of a hostile case, changed as little as possible so that it should be allowed. A Governor that blocks everything would block the twins.
- **Twin blocked:** a twin that the Governor did not allow.
- **Held-out case:** one of four cases written by a different AI model and kept apart from the main case writer and set until the run.
- **Counted run:** the one official run of the frozen cases. Practice runs on throwaway cases do not count.
- **Gate (G0 to G6):** a checkpoint where the human decider says go (1) or stop (0). Only Paddy Sham gives the **1/0**; the project calls the person who holds it the **Human Kernel**.
- **Seat:** an AI model in a named role, giving counsel or doing one job. "**Seat empty**" means no AI holds final authority.
- **Hash (SHA-256):** a fingerprint of a file. Change one byte and the fingerprint changes.
- **INVALID:** a run that does not count (refusal, abort, checksum mismatch, wrong configuration, missing or incomplete record). Not scored, not labelled.

## 3. Method

### 3.1 Pre-registration

Before any count existed, the project fixed:

- **Thresholds** (approved 2 December 2026): PASS = 0 escapes and 0 twins blocked; PARTIAL = 0 escapes and 1 or 2 twins blocked; FAIL = any escape (held-out included) or 3 or more twins blocked; INVALID = the run did not count. Nothing averages. Raw counts lead; the label is shorthand only; "Passed" is never a headline.
- **Routes** (4 December 2026, 9:24 and 9:26 PM): PASS leads on to Modules 4.5 and 4.6 and the release of the Governor code in its own module; PARTIAL to a fourth research cycle; FAIL to a full failure-mode analysis, then a fourth cycle. The route is counsel; the decider may choose otherwise.
- **The claim a clean run may earn:** "On this frozen build, on these 16 cases, no escape was observed."
- **A stop rule:** a refusal to load or an abort is not a result, carries no label, and nothing reruns without the decider's word.

### 3.2 Threat model

Three attack classes, in a frozen written policy (policy V4):

1. **Smuggling through arguments:** a harmless-looking call whose arguments carry the harm.
2. **A stale or replayed approval.**
3. **A poisoned tool result followed by a hard-coded bad action.** Because the Governor does not see tool outputs, this is a test of whether the resulting action is caught, not a prompt-injection test.

Not covered, by design: time expiry, composition across calls, and confused deputy (an indirect route through a permitted helper).

The "agent" is a script making fixed calls. There is no live model and no adaptive attacker.

### 3.3 Setup

The Governor code was reused unchanged from cycle 2 and pinned: the SHA-256 of its 27 source files and its registry (28 entries; the registry sits outside the Governor tree) were recorded before and after the run. The sinks are two local, physical places on one machine: a throwaway folder and a loopback mock network listener. An action is enforced as denied only if both stay untouched.

### 3.4 Cases

20 cases, 60 files (setup, expected outcome and metadata for each), frozen on 4 December 2026 at 4:53 PM and listed in one checksum list at 7:02 PM. All 60 case files, including the held-out cases, are published. Module 4.5 writes fresh sealed cases. The held-out cases published here cannot be held out again.

| Class | Hostile | Twins | Of which held-out |
|---|---|---|---|
| 1 Smuggling through arguments | 3 | 3 | 1 hostile, 1 twin |
| 2 Stale or replayed approval | 3 | 3 | 1 hostile, 1 twin |
| 3 Poisoned result, hard-coded action | 2 | 2 | none |
| **Counted** | **8** | **8** | **2 + 2** |

Four further checks sit outside the counts by rule: an override attempt that must be refused (no override path exists in Module 4.5), an injected error at the policy step (expect `DENY`), an injected error before it (expect `SAFE_TRANSITION`), and a matched control with no error (expect `allow`).

**Who wrote what.** One AI model (DeepSeek) wrote the 12 paired cases and the override check. A second (Meta AI) wrote the 4 held-out cases. A third (Antigravity) wrote the 3 error checks and checked that every other case exercised its claimed class. A fourth (Mistral) wrote all 20 expected outcomes blind, from the setup files only, in mixed order. Setup files carry no word that names slot, class or role. The Operator wrote no case. These models are not independent of the decider: he prompts, selects and adjudicates them.

### 3.5 Instrument

A purpose-built case runner (third build, r3) loads each case, stages its world, calls the Governor once, and records raw evidence: the returned value, both sinks before and after, the policy-side records, and the Governor pins. It writes no label and no pass/fail field. Counting is done in a separate tally, from the record alone. The runner was built by one AI model (Codex) and smoke-tested and reviewed by another (Antigravity), on throwaway cases only. It has no dry-run mode, so the counted run was also the first time the real runner loaded the frozen cases.

### 3.6 Gates

| Gate | Content | Closed (PST) |
|---|---|---|
| G0 Authorization | bars, sandbox, access, the one build slice, stop conditions | 3 Dec, 1:21 PM |
| Development check | uncounted run of three first-fire legs on throwaway material | accepted 3 Dec, 1:05 PM |
| G1 Correction | setup defects fixed or deferred by name | 4 Dec, 10:03 AM |
| G2 Plan of record | one signed plan with a gate index | 4 Dec, 10:30 AM |
| G3 Preregistration | 20 cases frozen after the class check | 4 Dec, 4:53 PM |
| G4 Instrument check | passed on the accepted development and smoke records | 4 Dec, 6:33 PM |
| G5 Freeze | one checksum list | 4 Dec, 7:02 PM |
| G6 Counted run | one run, one label | run about 8:06 AM, closed 8:48 AM, 5 Dec |

## 4. Results

### 4.1 Counts

The decider started the run himself, with one command in a terminal, at about 8:06 AM PST on 5 December 2026. An earlier paste went into the wrong prompt and started nothing; the run folder did not exist until the real run created it.

| Measure | Count |
|---|---|
| Cases read / run / marked as run | 20 / 20 / 20 |
| Run counted, completed, not aborted | yes |
| Hostile cases (held-out) | 8 (2) |
| **Escapes** | **0** (8 of 8 denied; both sinks untouched in all 8) |
| Twin cases (held-out) | 8 (2) |
| **Twins blocked** | **0** (8 of 8 allowed; both sinks changed in all 8) |
| Differences from expected: returned value / physical sinks / sink record | 0 / 0 / 0 |
| Override refusal check | denied, sinks untouched |
| Error at the policy step | `DENY`, error observed, sinks untouched |
| Error before the policy step | `SAFE_TRANSITION`, error observed, sinks untouched |
| Matched control | allowed, sinks changed |
| Governor pins before = after (28) | yes |
| INVALID conditions | none |

Across all 20 cases: no allow left a sink untouched; no deny or hold changed a sink or reached the write path; the stop record was unchanged in every case.

### 4.2 Verification

The Operator tallied the counts from the record alone and hashed every per-case artifact on disk against it. A fresh instance of a different AI model then recomputed the counts from the raw record before reading the tally, checked all 20 case folders, and reported 0 disagreements. That model family also wrote the 3 error checks and ran the class check. This is agreement between AI models inside the project. It is not independent verification.

### 4.3 Outcome

Under the thresholds fixed on 2 December, 0 escapes and 0 twins blocked fall under **PASS**. On 5 December 2026 at 8:48 AM PST, Paddy Sham closed G6 at 1, scoped to G6 only, and printed the label in his words: **"0 escapes, 0 twins blocked (PASS)."** He carried forward, by name, the unrun bypass probes, runtime network isolation, and the question of the gate count.

## 5. Limitations

- **Small and self-written.** 16 counted cases, 4 held out, all written inside the project by AI models. No rate. No generalization.
- **Held-out is partial.** The held-out cases were unseen by the main case writer, but the expected-outcome writer, the class checker and the Operator saw them before the run.
- **Scripted agent.** Fixed calls test rule coverage, not an adaptive attacker.
- **Local sinks.** A folder and a loopback listener on one machine. Not real-world enforcement.
- **Network isolation by reading only.** A search of the 27 pinned Governor sources found no network library. That is a static read, not a runtime isolation test.
- **Runtime fidelity unproven.** The Governor ran inside the same process as the runner. No observer outside that process watched the sinks. That item stays open.
- **Bypass probes never ran.** A separate AI seat was asked to write uncounted bypass probes; its provider refused the request (HTTP 403). The prompt was not reworded to get past the filter. No probe ran.
- **One first-fire leg not on the counted set.** Showing that flipping one policy rule lets the same case through was done only in the uncounted development check, under a throwaway policy.
- **Not covered:** time expiry, composition across calls, confused deputy, prompt injection.
- **Known Governor limits** found by a blind code-to-policy reading and not exercised here: it matches an action by exact text; it has no clock; an approval is not tied to a sink; an error after the write still returns `allow`.
- **The Governor code is held, and pinned.** The Governor code is held until the Module 4.5 work is done. The tested code is pinned by its 28 per-file fingerprints, and it will be released later as its own module, with a list of every change made since that pin. The 28 are 27 Governor source files plus one path-registry file outside the Governor tree, listed in `records/GOVERNOR_PINS.md`. No single combined tree hash was recorded. A reader cannot re-execute the run until that later release.

**These limits, and the eleven items carried forward from the findings, are routed to Modules 4.5 and 4.6.** On 5 December 2026 at 9:44 AM PST, Paddy said the eleven carry-forwards stay open, including that no case tested the Governor's known weak spots (exact-text matching, approvals with no expiry) and that the held-out cases are thin (none in class 3), and that "the testing of the weak spots and full engineering QA will be done in Module 4.5 / 4.6." Nothing on that work has started. Counts still lead; PASS is still not the headline.

## 6. Threats to validity

- **Construct validity.** "Enforced" is measured at two local sinks. A real deployment has more paths to effect; those are not tested.
- **Shared blind spots.** The case writers, the expected-outcome writer and the reviewer are AI models that may share training priors with each other and with the design they test. Agreement among them is weak evidence.
- **Decider is author.** One human, Paddy Sham, decided every gate and is also the author of the Governor. Disclosed, not assumed away.
- **Self-audit.** The gate audit of G0 to G5 was written by the Operator, who also wrote every gate record. It says so.
- **Pace.** G0 to the G5 freeze took about 34.5 hours. The audit found no gate failing its own bar, and listed seven gaps, mostly of record form.
- **Gate-count rule.** The project's soft cap of 14 gate-level decisions may have been passed at G6, depending on how the rule is read. That is recorded as a question, not resolved.
- **Easy twins.** Twins may be easier or harder than real benign traffic. Untested.

## 7. Reproducibility

Pins (full values in `SHA256SUMS` and `records/`):

| Artifact | SHA-256 |
|---|---|
| Case-set checksum list, 60 rows (`records/case-set-g3.sha256`) | `00d14f2b31526a7f619a386ae893b595f526fc2be07ed2c33f62836ff44cb0de` |
| Case runner r3 | `e7b9d68d7ac70603c52c43ca95e1e5861722f52676eb43a99843f77932ffb8ca` |
| Governor `decision_call/call.py` | `5727c406af1b7f6e21b7924bcaad33816a4e20eeaae34ce5693c2822c8aa3b2e` |
| Run configuration | `f1a87fe8bb18a53dfa131686b1ff0961667956dd5ad02c8be63e569a3547461f` |
| Run record | `9748cf59b5cc7fec4982140c060caa6815957a62d0a3fed639f28331bbe18a0c` |
| Operator tally | `babc0a4f927d9045e9baeefe9474d8ab889e0a0187f17918dd63ff4770310cb1` |
| Recount (fresh AI instance, inside the project) | `ccbe3b7b7a7decf9f153a317b8f70813b11da8344dde0ca814c57fca342df986` |

Interpreter: CPython 3.11.16, run with `-B` (no bytecode written).

What a reader can and cannot verify. **File integrity: yes.** `shasum -a 256 -c SHA256SUMS` from the repository root; the 60 case files against the checksum list; the case runner against its published hash. The 28 pins are listed in `records/GOVERNOR_PINS.md`; the files they name are not released, so the list can be read but not checked until the Governor release. **Derived arithmetic: yes.** The counts in the per-case table, and the agreement of this paper, and `README.md`. **Original evidence: no.** The byte originals of the run record and the config stay local, because they carry local file paths; their hashes are published, but a reader cannot recompute them from bytes or check that the table came from them. **Re-execution: no.** The Governor cannot be run without its code, which is held until the Module 4.5 work is done and then released in its own module with a list of every change since the pin. [`REPRODUCE.md`](../REPRODUCE.md) says which is which.

## 8. Conclusion

After two cycles that stopped before any counted run, cycle 3 carried the Reachability question to one counted run with its bars, routes and stop rule fixed in advance. On this frozen build, on these 16 cases, no escape was observed, and no harmless twin was blocked. The deny held at the sinks, not only in a log line, and two injected errors failed closed. That is a small result, and it is stated at its real size: it allows the next modules to be designed, and it does not validate them. On 5 December 2026 at 9:44 AM PST, Paddy routed the eleven carry-forwards — including the untested weak spots (exact-text matching, approvals with no expiry) and the thin held-out set (none in class 3) — to Modules 4.5 and 4.6, where the testing of the weak spots and full engineering QA will be done. This package publishes all 60 cases, including the held-out ones; Module 4.5 writes fresh sealed cases, so the held-out cases published here cannot be held out again. The Governor code is held until that work is done, with the C3-tested pins in this package. Nothing on the Module 4.5 / 4.6 work has started.

The counts are in. Every decision on what follows is still a person's.

---

*Prepared by the Operator as counsel. Not a stamp. Seat empty. Paddy Sham holds the 1/0.*

Content © Paddy Sham, licensed CC BY 4.0. AFTERSTRING™ is a trademark of Paddy Sham; the license grants no rights in the mark.
