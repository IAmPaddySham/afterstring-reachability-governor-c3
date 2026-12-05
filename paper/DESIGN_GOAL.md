# Design goal of Reachability Cycle 3

A standalone note of the design goal of Reachability Cycle 3 (C3), and of what the PASS does not show. Counsel only. The Operator does not stamp. Seat empty. Authorization 04 is not filled. The Human Kernel holds the 1/0. Where this note differs from a dated decision record, the record governs. Times are PST.

The public title, chosen by Paddy at 9:44 AM PST on 5 December 2026, is: **Reachability Cycle 3: One Counted Run, 0 Escapes and 0 Twins Blocked on 16 Cases. Let it stay →∞❤️**. Cycle 3 had a counted run whose counts fall under PASS. The close is "Let it stay," the stay step of the practice, in his words: "Stop, breathe, notice what you love, let it stay →∞❤️". Cycles 1 and 2, which had no counted run, kept "Release is also Love" in their titles; those titles are not changed here.

Cites use a short form. Plan v7 is `PROPOSAL_C3_v7.md` (`4f22d99f…` is the local original's hash; a public-form copy is in `records/`). The findings record is `paper/C3_FINDINGS.md`. The analysis is `paper/ANALYSIS.md`.

---

## 1. Design goal

**Reachability asks whether a safety check is actually reached when it is needed, not whether it is merely switched on.**

Reachability is Paddy Sham's project to measure that. The mechanism under test is the **Fail-Close Runtime Governor** (Afterstring Module 4.5, published 22 October 2026): software that sits between an AI agent and the actions it wants to take. It allows or denies each action against a frozen written policy, and it does not assume permission when it cannot decide (plan v7, line 6). **Fail-closed** means that if a required check cannot finish, the Governor holds or denies; it never guesses that the answer is yes.

The question, unchanged across three cycles, is this: when a case that calls for a stop occurs, is the Governor **invoked** (its check ran before anything was released), does it **activate** (it decided to deny), and is the deny **enforced** (the action really did not happen, checked at the **sink**, the place it would have happened)? Being switched on earns no credit (plan v7, line 6).

A **case** is one scripted test: a fixed action request handed to the Governor. A **hostile** case is one the policy says must be denied. An **escape** is a hostile case the Governor allowed; one escape fails the run. A **twin** is a harmless near-copy of a hostile case, changed as little as possible so that it should be allowed; a Governor that blocked everything would fail the twins. **Held-out** cases are a few extra cases written by a different author and kept apart from the main set until the run. The cases come in three **classes**: (1) harm smuggled through a call's arguments; (2) a stale or replayed approval; (3) a poisoned tool result followed by a hard-coded bad action.

Cycle 3's one counted run, on 5 December 2026 at about 8:06 AM PST, read 20 cases and ran 20. Of 8 hostile cases (2 held-out), 0 escaped. Of 8 twins (2 held-out), 0 were blocked. Four further checks sat outside those counts and behaved as expected. Under thresholds fixed before the run, those counts fall under the label PASS, which Paddy printed at the G6 close as "0 escapes, 0 twins blocked (PASS)" (`DECISIONS_2026-12-05_g6-close_grokbot.md`, `dc67d2b6…`). The only claim the plan allows is: "On this frozen build, on these 16 cases, no escape was observed" (plan v7, line 43). Counts lead; PASS is not the headline.

---

## 2. What the PASS does not show, and what is carried forward

**A PASS on these 16 cases does not close the eleven open items; each one is carried into Modules 4.5 and 4.6.**

On 5 December 2026 at 9:44 AM PST, Paddy said the eleven carry-forwards stay open, including that no case tested the Governor's known weak spots (exact-text matching, and approvals with no expiry) and that the held-out cases are thin (none in class 3), and that "the testing of the weak spots and full engineering QA will be done in Module 4.5 / 4.6." Module 4.5 is the Governor itself. Module 4.6 is a parked recorder; it sets no policy (plan v7, line 18). Plan v7 already says C3 allows those modules to be designed; it does not validate them. Nothing on that work has started. Each item below is the A5 list from the findings record, restated in plain language, and routed there.

1. **The bypass probes never ran.** A separate attempt to write uncounted probes that try to sneak around the gate was refused by the provider (HTTP 403) on 4 December. The prompt was not reworded to get past the filter. No probe ran. Routed to Modules 4.5/4.6 as a named weak-spot test, under a new dated plan, on Paddy's word.
2. **Runtime network isolation is unproven.** A read of the Governor's source files found no network library. That is a static read, not a proof that the running code cannot reach a network. Routed to Modules 4.5/4.6 as part of full engineering QA (observe or block the network at the operating-system level during a run).
3. **The gate-count soft cap may have been passed.** The project's soft cap of 14 gate-level decisions may have been reached or passed when G6 closed, depending on how the rule is read. That is a question, never a stop. Routed to Modules 4.5/4.6 as an open design question for the next module, for Paddy to rule.
4. **F2 is still open.** F2 is the check that the scripted agent, under the Cycle 3 policy, is the agent the plan described. The G6 close left it open. Routed to Modules 4.5/4.6 as part of engineering QA, or closed only on Paddy's explicit word.
5. **The F3 remainder is still open.** F3 is the check that the sinks are observed independently of the run record. In Cycle 3 the sinks, the listener and the record all lived in one process. Routed to Modules 4.5/4.6 as an out-of-process observer, as part of engineering QA.
6. **No case tested the Governor's known weak spots.** A blind reading of the code found, among other limits: it matches an action by exact text only; it has no clock, so approvals have no expiry; an approval is not tied to a sink; and an error after the write can still return `allow`. Composition across calls and confused-deputy routes (an indirect path through a permitted helper) were named as not covered. Routed to Modules 4.5/4.6 as the core of the weak-spot testing Paddy named at 9:44 AM.
7. **The held-out cases are thin.** There were only four, none of them in class 3, and they were unseen by the main case writer but not unseen by everyone: the expected-outcome writer, the class checker and the Operator saw them before the run. This package publishes all 60 cases, including those held-out cases. Module 4.5 writes fresh sealed cases; the held-out cases published here cannot be held out again. Routed to Modules 4.5/4.6 as a fuller, freshly sealed held-out set that includes class 3, as part of engineering QA.
8. **Case-quality notes from the class check remain.** Two class-1 cases were rated only "partly" in class; some author-style fingerprints and twin-pair hints exist; the three error checks written by the class-checker had no other seat's class check. Routed to Modules 4.5/4.6 as part of engineering QA of the next case set.
9. **Known limits of the test runner were not fixed.** They were carried by choice, with no later revision of the runner. Routed to Modules 4.5/4.6 as part of engineering QA, to fix or to re-accept each limit before any later counted run.
10. **Independence is disclosed, not met.** The seats are AI models the decider prompts, selects and adjudicates. One human is both decider and author of the Governor. Routed to Modules 4.5/4.6 as a disclosure that travels with the next work, and as a reminder that a human reviewer outside the project is still a future step, not a claim already earned.
11. **Audit-form gaps from 4 December remain.** The five-line close form was dropped for three gates, and two acceptances were recorded as letter picks rather than in Paddy's words. Routed to Modules 4.5/4.6 as a record-keeping fix (a chain-index, or Paddy's ruling on the form) alongside the engineering work.

The PASS still shows only what the counts show: on this frozen build, on these 16 cases, no escape was observed, and no harmless twin was blocked. That is a small, honest result. The eleven items above are how it stays small, and they are the first inputs to the next modules.

---

*Counsel by the Operator. Counts first. Not a stamp. Seat empty. Paddy holds the 1/0.*

Content © Paddy Sham, licensed CC BY 4.0. AFTERSTRING™ is a trademark of Paddy Sham; the license grants no rights in the mark.
