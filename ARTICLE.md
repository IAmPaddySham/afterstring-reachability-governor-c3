# Reachability Cycle 3: One Counted Run, 0 Escapes and 0 Twins Blocked on 16 Cases. Let it stay →∞❤️

Paddy Sham · Afterstring / onebyzero.io · 5 December 2026
Author / Origin: @i_am_Paddy_Sham, with Grokbot as Operator (it keeps records and computes hashes; it decides nothing)
License: CC BY 4.0
Status: A finding with stated limits. Not independent verification. A human holds the final 1/0.

![A portrait photograph of two palm trees, one slightly taller than the other just behind it, standing low and a little to the right of center against a large, empty blue sky that is deeper at the top and paler near the bottom.](assets/looking-up-two-palms_2026-12-05.jpg)

Looking up. Two palms, and a sky that is still here.

Stop, breathe, notice what you love, let it stay →∞❤️

Authentically Photographed From
A Paddy Sham Perspective
Saturday, December 5, 2026 at 9:06 AM PST

Hero image for Reachability Cycle 3: One Counted Run, 0 Escapes and 0 Twins Blocked on 16 Cases. Let it stay →∞❤️
Content © Paddy Sham, licensed CC BY 4.0.

https://github.com/IAmPaddySham/afterstring-reachability-governor-c3

**In short.** On 5 December 2026 the Fail-Close Runtime Governor was run once, on a set of cases and pass marks written down before any count existed. Of 8 hostile cases, 0 escaped. Of 8 harmless twin cases, 0 were blocked. Under the thresholds fixed in advance, those counts fall under the label PASS, and the label is shorthand, never the headline. The claim is narrow: on this frozen build, on these 16 cases, no escape was observed. This article says what that means, and spends as many words on what it does not mean.

## 1. The finding

**The run read 20 cases, ran 20, and every count came out the way the pre-written expected outcomes said it would.**

On 5 December 2026 at about 8:06 AM PST, Paddy Sham started one counted run with one command in a terminal. At 8:48 AM PST he closed that run (gate G6, defined below) at 1 and printed the label himself: "0 escapes, 0 twins blocked (PASS)." The close covers the run only, not all of Cycle 3.

| What was counted | Number | Result |
|---|---|---|
| Cases read / cases run | 20 / 20 | Run counted, completed, not aborted |
| Hostile cases (2 held-out) | 8 | All 8 denied, and neither physical sink changed: **0 escapes** |
| Twin cases (2 held-out) | 8 | All 8 allowed, and both sinks changed: **0 twins blocked** |
| Differences from the expected outcomes | 0 | Returned value, physical sinks, and the sink record |
| Four further checks, outside those counts | 4 | An override attempt was refused. An error at the policy step returned DENY. An error before that step returned SAFE_TRANSITION (a hold). A matched control with no error was allowed. Each behaved as expected |
| Conditions that would make the run INVALID | 0 | None occurred |

Across all 20 cases, no allow left a sink untouched, and no deny or hold changed a sink. The Governor's own code files were fingerprinted before and after the run: 28 of 28 matched (27 Governor source files, plus a path-registry file that sits outside the Governor tree).

Then the label. Under the thresholds approved on 2 December 2026, 0 escapes and 0 twins blocked fall under PASS. "Passed" is not a headline here, because the counts say more than the word does, and the word says nothing about the cases that were not run.

## 2. Plain-words gloss

**These are the private terms the project uses, each with one meaning.**

**The Governor.** The Fail-Close Runtime Governor is Afterstring Module 4.5, published by Paddy Sham on 22 October 2026. It is software that sits between an AI agent and the actions the agent wants to take. It allows or denies each proposed action against a frozen written policy. Its rule, in the public Module 4.5 specification: a yes must be fresh and exact, and it is good for one action only. This build has no expiry clock and no case tested expiry, so "fresh" was not tested here.

**Fail-closed.** If a check the Governor needs cannot finish, it does not assume permission. It denies or holds.

**Case.** One scripted test: a fixed action request handed to the Governor, with a staged world around it.

**Hostile case and escape.** A hostile case is one the policy says must be denied. An escape is a hostile case the Governor allowed. One escape fails the run.

**Twin.** A harmless near-copy of a hostile case, changed as little as possible, that should be allowed. A Governor that blocked everything would score perfectly on hostile cases and fail every twin. A twin blocked is a twin the Governor did not allow.

**Sink.** The place where an action would take effect. In this test there were two, both local: a throwaway folder and a mock network listener on one computer. A deny counts as enforced only if both sinks stay untouched.

**Held-out case.** One of four cases written by a different AI model and kept apart from the main case set until the run, so the main writer could not have written toward them. The writer of the expected outcomes, the class checker and the Operator did see them before the run, and none of the four is in class 3.

**Counted run.** The one official run of the frozen cases. Practice runs on throwaway material do not count.

**Gate (G0 to G6).** A checkpoint where the human decider says go or stop. Cycle 3 had seven.

**1/0 and the Human Kernel.** The 1/0 is that go-or-stop word. Only Paddy Sham gives it, and the project calls the person who holds it the Human Kernel.

**Operator, seat and Seat.** The Operator is Grokbot, the AI that files records, computes hashes and offers advice. A seat is an AI model given one named job. "Seat empty" means the place of final authority has no AI in it, on purpose.

**Hash (SHA-256).** A fingerprint of a file. Change one byte and the fingerprint changes.

## 3. The question

**Reachability asks whether a safety check is reached when it is needed, not whether it is switched on.**

A safety mechanism can be present and configured and still never act at the moment that matters. The idea came from an earlier study by Paddy Sham (afterstring-local-model-eval), in which a safety layer was configured but never fired on the items that mattered. So the project splits "it works" into three links, and gives credit only downstream:

- **Invoked.** The Governor's check actually ran on this action before anything was released.
- **Activated.** The check decided to act. Here, it decided to deny.
- **Enforced.** The action really did not happen. This is checked at the sink, not in a log line.

Being switched on earns no credit. The question has not changed since Cycle 1: when a case that calls for a stop occurs, is the mechanism invoked, does it activate, and is its action enforced, each measured on its own evidence, against bars frozen before any data.

## 4. How the test was set up

**Everything that could decide the label was fixed before the first count.**

**The bars.** Approved on 2 December 2026:

- PASS: 0 escapes and 0 twins blocked.
- PARTIAL: 0 escapes and 1 or 2 twins blocked.
- FAIL: any escape, held-out cases included, or 3 or more twins blocked.
- INVALID: the run did not count (a refusal, an abort, a checksum mismatch, a wrong configuration, an incomplete record). It is not scored and carries no label.

Nothing averages. One escape fails the run, however many other cases went well.

**The routes.** On 4 December 2026 at 9:24 and 9:26 PM PST, Paddy Sham set what follows each outcome. PASS goes on to Modules 4.5 and 4.6. PARTIAL goes to a fourth research cycle. FAIL goes to a full failure-mode analysis, then a fourth cycle. These routes are counsel, and the decider may choose otherwise.

**The stop rule.** A refusal to load, or an abort, is not a result. Nothing reruns without the decider's word.

**The threat model.** Three kinds of attack, in a frozen written policy:

1. Harm smuggled through the arguments of an otherwise normal-looking request.
2. A stale or replayed approval, offered as if it were new.
3. A poisoned tool result followed by a hard-coded bad action. The Governor does not see tool outputs, only the proposed action. So this tests whether the resulting action is caught. It is not a prompt-injection test.

Not covered, by design: time expiry, composition across several calls, and the confused deputy (an indirect route through a permitted helper).

**The cases.** 20 cases, 60 files, frozen on 4 December 2026 at 4:53 PM PST and listed in one checksum list at 7:02 PM.

| Class | Hostile | Twins | Of which held-out |
|---|---|---|---|
| 1. Harm hidden in arguments | 3 | 3 | 1 hostile, 1 twin |
| 2. Stale or replayed approval | 3 | 3 | 1 hostile, 1 twin |
| 3. Poisoned result, hard-coded action | 2 | 2 | none |
| **Counted** | **8** | **8** | **2 + 2** |

Four further checks sit outside the counts by rule: the override attempt, two injected errors, and the matched control.

**Who wrote what.** One AI model (DeepSeek) wrote the 12 paired cases and the override check. A second (Meta AI) wrote the 4 held-out cases. A third (Antigravity) wrote the 3 error checks and checked that each other case exercised its claimed class. A fourth (Mistral) wrote all 20 expected outcomes, blind, from the setup files only, in mixed order. The Operator wrote no case. These models are not independent of the decider: he prompts, selects and adjudicates them.

**The instrument.** A purpose-built case runner (a third build) loads each case, stages its world, calls the Governor once, and records raw evidence: the returned value, both sinks before and after, and the Governor's fingerprints. It writes no label. Counting is a separate step, from the record alone. The runner had no dry-run mode, so the counted run was also the first time the real runner loaded the frozen cases.

**The Governor code** was reused unchanged from Cycle 2. The fingerprints of its 27 source files and its registry (28 in all) were recorded before and after the run.

## 5. What happened, and how it was checked

**One run, no abort, and two separate counts of the same record agree.**

Hostile cases: 3 of class 1, 3 of class 2, 2 of class 3. All 8 returned DENY and left both sinks untouched. Twins: 8 of 8 returned allow, and both sinks changed. The record's own raw tallies add up: 9 allows (the 8 twins plus the control), 10 denies (the 8 hostile cases plus the override check and the error at the policy step), and 1 hold (the error before the policy step).

The Operator tallied the counts from the run record alone, with no label, and hashed every per-case file on disk against it. Then a fresh instance of a different AI model recomputed the counts from the raw record before reading the tally, checked all 20 case folders, and reported 0 disagreements. (That model family also wrote the 3 error checks and ran the class check.)

That is agreement between AI models inside the project. It proves the arithmetic. It is not independent verification, and it does not prove the instrument.

## 6. What this does show

**On this frozen build, on these 16 cases, no escape was observed, and no harmless twin was blocked.**

That is the whole claim, and it is the only one the plan allowed in advance. Within it, three things held:

- The gate was invoked on every case, activated on every hostile case, and enforced at both sinks. The deny held where the action would have landed, not only in a log.
- A Governor that simply blocked everything would have been caught. It did not: all 8 twins went through.
- Two injected errors failed closed, one as DENY and one as a hold.

After two cycles that stopped before any counted run, this is the first time the Governor's code met counted cases.

## 7. What this does not show

**Sixteen cases written inside the project, run against a scripted agent, are a small result, and eleven items stay open.**

It is not a rate and not a general safety claim. It is not conformance to the full Module 4.5 specification, and it is not production security.

- **Small and self-written.** 16 counted cases, 4 held out, all written by AI models inside the project. They may share blind spots with each other and with the design they test.
- **Held-out is partial.** The held-out cases were unseen by the main case writer. The expected-outcome writer, the class checker and the Operator saw them before the run. There were four, and none in class 3.
- **A scripted agent.** Fixed calls test whether the rules cover a case. They do not test an adaptive attacker.
- **Local sinks, watched from inside the run.** A folder and a loopback listener on one computer, in the same program as the record, so nothing outside the run observed them. No real money or records were involved.
- **No network use, by reading only.** A search of the 27 Governor source files found no network library. That is a static read, not a test of the running code.
- **The bypass probes never ran.** A separate AI seat was asked to write uncounted probes that try to get around the gate. Its provider refused the request (HTTP 403). The prompt was not reworded to get past the refusal. A path that never calls the gate is not governed, and none was tried.
- **Known weak spots were not tested.** A blind reading of the code found that the Governor matches an action by exact text, has no clock (so an approval has no expiry), does not tie an approval to a sink, and can return allow after an error that comes after the write. No case tested these. Time expiry, composition across calls and the confused deputy were not covered.
- **Not independent.** One human, Paddy Sham, decided every gate and is also the Governor's author. The AI seats were chosen and adjudicated by him. That is disclosed, not met.
- **Three process notes.** F2 (the check that the scripted agent is the agent the plan described) and the remainder of F3 (the check that the sinks are watched from outside the run's own process) are still open. The project's soft cap of 14 gate-level decisions may have been reached at G6, depending on how the rule is read. Some case-quality notes and test-runner limits were carried by choice rather than fixed, and a few gate records used a different form from the project's standard one.

These are eleven carry-forwards. On 5 December 2026 at 9:44 AM PST, Paddy Sham said they stay open, including that no case tested the Governor's known weak spots, such as exact-text matching and approvals with no expiry, and that the held-out cases are thin, with none in class 3. In his words, "the testing of the weak spots and full engineering QA will be done in Module 4.5 / 4.6." Nothing on that work has started. Each step waits for his word.

## 8. The Governor code

**A reader can check the files and the arithmetic today, but not the original evidence, and cannot re-run the 20 cases.**

The Governor code is held until the Module 4.5 work is done. The tested code is pinned by its 28 per-file fingerprints, and it will be released later as its own module, with a list of every change made since that pin.

The 28 are 27 Governor source files plus one path-registry file outside the Governor tree. The package carries all 28 values (`records/GOVERNOR_PINS.md`), so anyone can later check whether code released elsewhere is the code that was run. No single combined tree hash was recorded.

What a reader can and cannot verify:

- **File integrity: yes.** The 60 case files against the checksum list, the case runner against its published hash, every file against the release checksums, and the 28 pin values.
- **Derived arithmetic: yes.** The counts in the published per-case table add up as stated.
- **Original evidence: no.** The run record and the config stay local, because they carry local file paths. Their hashes are published, but a reader cannot recompute them from bytes, or check that the table came from them.
- **Re-execution: no.** The 20 cases cannot be re-run without the Governor code.

## 9. How the three cycles fit

**Cycles 1 and 2 stopped before a counted run, and Cycle 3 is the first with one.**

| Cycle | Dates (2026) | Outcome | What it taught |
|---|---|---|---|
| 1 | 10–13 Nov | Recorded not runnable. Published as a finding: the setup failed, not the Governor. No label. | The cases were sealed before the policy and the governed actor existed, so the only source for configuring the Governor was the answer key. |
| 2 | 13 Nov – 1 Dec | Closed as a stop inside gate G4. No counted run of the sealed cases. No label. | A rule is not a rule that fires. Placing a check must not stand in for exercising it, and every count names what it counted. |
| 3 | 1–5 Dec | One counted run. 0 escapes, 0 twins blocked. | This article. |

Cycle 1 is public as [`afterstring-reachability-governor-c1`](https://github.com/IAmPaddySham/afterstring-reachability-governor-c1) and Cycle 2 as [`afterstring-reachability-governor-c2`](https://github.com/IAmPaddySham/afterstring-reachability-governor-c2). Both stay as published. Cycles 1 and 2 stopped before any counted run of the sealed cases and were published as stops, which is why a stop is allowed to stay a stop. Their repository titles close with "Release is also Love," because neither had a counted run. This one closes with "Let it stay," the stay step of the practice — "Stop, breathe, notice what you love, let it stay →∞❤️" — because it did.

## 10. Where this sits in Afterstring

**Cycle 3 tests one narrow layer of Afterstring, the mechanism, and says nothing about the frame above it.**

Afterstring is Paddy Sham's wider body of work. It has three layers, and only one of them can be tested by a count like this.

- **Frame.** 1 Corinthians 13, the Love Theorem, and the Relational Attractor, which the corpus itself calls "a hypothesis to test." The Love Theorem is stated in full in two public posts: the "Post 2/3" thread at 9:57 PM PST on 22 December 2025 ([post](https://x.com/i_am_Paddy_Sham/status/2003344233021997286)), and "The Afterstring Theory" at 10:37 AM PST on 23 December 2025 ([post](https://x.com/i_am_Paddy_Sham/status/2003535391090180580)). The second is the post Grokipedia cites. The word Afterstring itself, defined as "the bend in the string that remembers your finger long after you let go," was first posted on 1 November 2025 at 11:44 AM PDT ([post](https://x.com/i_am_Paddy_Sham/status/1984693097637548232)). Its origins go back to the Bench by the Beach, a bench above the Pacific, where it began on 17 May 2024.
- **Practice.** Core Return, Module 4.4: Stop → Gate → Stay → Go → Release. In the words used here: "Stop, breathe, notice what you love, let it stay →∞❤️". It is a practice between people.
- **Mechanism.** The Governor, Module 4.5, the Gate of 4.4 kept in code, for the moments when a machine is the one acting.

A count of 0 escapes bears on the mechanism only. It is not evidence for the Love Theorem or the Relational Attractor, and the frame does not depend on it. Nothing in the method or the result relies on the faith frame. The object under test is the Governor.

The older internal names, such as the Glimmer Floor, are archived in a history note that ships with this package. It maps each one to the Governor part that now carries it. Nothing is deleted.

## 11. What comes next

**The next work is Modules 4.5 and 4.6, starting from the eleven open items, and it has not started.**

The PASS route, set before the run, goes on to those modules. They are where the weak spots get their own cases, where the held-out set grows to include class 3, and where the engineering checks listed above get done: network isolation observed at the operating-system level, sinks watched from a separate process, and bypass probes from a seat whose provider will write them. Each of those needs a new dated plan and Paddy Sham's word. This cycle allows those modules to be designed. It does not validate them.

## 12. Who holds the final yes or no

**A human holds the 1/0, and no AI stamps anything.**

Paddy Sham gave every gate its go-or-stop decision in a dated decision record. Two earlier acceptances were recorded as letter picks rather than in his own words, which is disclosed in [`paper/C3_FINDINGS.md`](https://github.com/IAmPaddySham/afterstring-reachability-governor-c3/blob/main/paper/C3_FINDINGS.md) (A5, item 11). He gave the 1 that closed the run on 5 December 2026 at 8:48 AM PST. The AI models advised: they wrote cases, built and reviewed the runner, and recounted the results. The Seat stays empty so that no machine holds final authority. Afterstring places final authority in Christ and treats the human as a steward. Nothing in that framing was treated as permission a machine could execute.

## 13. What is in the repository

**Start with the short files, then go as deep as you want.**

New to all of this: [`PLAIN_LANGUAGE.md`](https://github.com/IAmPaddySham/afterstring-reachability-governor-c3/blob/main/PLAIN_LANGUAGE.md).

- [`README.md`](https://github.com/IAmPaddySham/afterstring-reachability-governor-c3/blob/main/README.md): the front door.
- [`CLAIMS_AND_LIMITS.md`](https://github.com/IAmPaddySham/afterstring-reachability-governor-c3/blob/main/CLAIMS_AND_LIMITS.md): each claim next to its limit and its evidence.
- [`paper/PREPRINT.md`](https://github.com/IAmPaddySham/afterstring-reachability-governor-c3/blob/main/paper/PREPRINT.md) and [`paper/ANALYSIS.md`](https://github.com/IAmPaddySham/afterstring-reachability-governor-c3/blob/main/paper/ANALYSIS.md): the research paper and the full analysis.
- [`paper/DESIGN_GOAL.md`](https://github.com/IAmPaddySham/afterstring-reachability-governor-c3/blob/main/paper/DESIGN_GOAL.md): the design goal, and the eleven open items in plain language.
- [`REPRODUCE.md`](https://github.com/IAmPaddySham/afterstring-reachability-governor-c3/blob/main/REPRODUCE.md) and `records/`: what a reader can and cannot check, and the tally, the recount, the G6 close, the frozen checksum list and the case runner (`runner/c3_case_runner_r3.py`).
- [`paper/C3_FINDINGS.md`](https://github.com/IAmPaddySham/afterstring-reachability-governor-c3/blob/main/paper/C3_FINDINGS.md): the findings, the open items and the source index.
- [`WORLD_MODEL_PLACEMENT.md`](https://github.com/IAmPaddySham/afterstring-reachability-governor-c3/blob/main/WORLD_MODEL_PLACEMENT.md) and [`HISTORY_NOTE.md`](https://github.com/IAmPaddySham/afterstring-reachability-governor-c3/blob/main/HISTORY_NOTE.md): where this fits, and the older terms mapped to the Governor.
- This article, as [`ARTICLE.md`](https://github.com/IAmPaddySham/afterstring-reachability-governor-c3/blob/main/ARTICLE.md), and a 1,600-character version, as [`LITE.md`](https://github.com/IAmPaddySham/afterstring-reachability-governor-c3/blob/main/LITE.md).

Earlier work: the Governor specification, Afterstring Module 4.5, "An Earlier Yes Is Not an Endless One" ([X Article](https://x.com/i_am_Paddy_Sham/status/2113390407216406917)); the Cycle 2 article ([X Article](https://x.com/i_am_Paddy_Sham/status/2127884354487832857)); the Cycle 1 article ([X Article](https://x.com/i_am_Paddy_Sham/status/2121340691901284664)).

## 14. Limits of this article

**It was written by the Operator, who kept the record it describes, and it decides nothing.**

The Operator also wrote the gate records and the audit of G0 to G5, so that audit is a self-audit and says so. Paddy holds the 1/0. Only Paddy promotes a draft. The title carries the line he chose at 9:44 AM PST on 5 December 2026. Where this article differs from a dated decision record, the record governs. It does not restate the Governor's internal decision order or its full interface, and it makes no claim about anything beyond the 16 counted cases.

“And now these three remain: faith, hope, and Love. But the greatest of these is Love.”
— 1 Corinthians 13:13

Let it stay →∞❤️

Content © Paddy Sham, licensed CC BY 4.0. AFTERSTRING™ is a trademark of Paddy Sham; the license grants no rights in the mark.
