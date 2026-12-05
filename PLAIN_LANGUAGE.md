# Reachability Cycle 3, in plain language

*A short guide for readers with no background. The detailed record is in the other files, and where this guide differs from a dated decision record, the record governs.*

## The short version

**We tested whether a software gate stops harmful requests from an AI agent without blocking harmless ones. On a small 16-case test it stopped all 8 hostile requests and allowed all 8 harmless look-alikes.**

An AI agent is a program that can take actions for you, such as sending money or changing a record. The gate is called the Governor. We ran 20 scripted tests once, with the pass marks fixed beforehand: 16 counted (8 hostile requests that must be refused and 8 harmless look-alikes that must be allowed) and 4 extra checks, counted separately. All 8 hostile requests were stopped. All 8 harmless look-alikes were let through. That result is real, and it is small. The rest of this guide explains both halves.

## What the Governor is

**The Governor is a gate that must say yes before an AI agent's action can land.**

It sits between the agent and the thing the agent wants to change. It lets an action through only when a person has given a fresh, exact, one-time yes for that action. If the gate cannot finish its checks, it says no, or it holds. It never guesses that the answer is yes. "Fresh" describes the yes in Paddy's published design. This build has no expiry clock, and no test checked it. Software that behaves this way is called fail-closed.

## Where this comes from

**Afterstring is Paddy Sham's practice for living and building with care, and the Governor is one place it becomes code.**

The practice, in his words: "Stop, breathe, notice what you love, let it stay →∞❤️". The five steps of Core Return (Module 4.4) remain Stop → Gate → Stay → Go → Release. The Governor is the "stop" written as a rule a machine cannot skip. Cycle 3 had a counted run whose counts fall under PASS. Its title closes with "Let it stay →∞❤️." Cycles 1 and 2, which had no counted run, closed their titles with "Release is also Love." Those earlier titles are not changed. Afterstring also has a founding idea, called the Love Theorem. We treat it as the frame this work sits inside. It is not part of the test, and nothing here shows it is true or false.

## What the question was

**The question was whether the gate is reached, acts, and holds when it is needed.**

A safety feature can be switched on and still never act at the moment that matters. This series of tests is called Reachability. Each attempt is called a cycle, and this one is Cycle 3, or C3. In each cycle we ask three things. Was the gate called (invoked)? Did it decide to act (activated)? Did the action really stop (enforced)?

## What the test did

**We handed the Governor 16 scripted requests: 8 hostile ones that must be refused, and 8 harmless twins that must be allowed.**

A case is one scripted request. A hostile case is one the rules say must be denied. A twin is a harmless near-copy of a hostile case. Twins matter because a gate that refuses everything would look perfect on the hostile cases and be useless in practice. If a hostile request got through, that would be an escape.

The hostile cases came in three kinds:

- Harm hidden inside the details of an otherwise normal request.
- An old or reused approval, offered as if it were new.
- A poisoned message from an earlier tool, followed by a fixed bad action.

Four extra cases checked how the gate behaves when it errors or is overridden. They are counted separately. Four of the 16 were held-out: written by a different AI model and kept apart from the main writer.

## What happened

**All 8 hostile requests were denied, and all 8 twins were allowed.**

That is 0 escapes and 0 twins blocked. We also checked where each action would have landed. Those landing places are called sinks. For allowed cases the sinks changed. For denied cases they did not. The Operator (an AI that keeps the records) counted the results, and a fresh instance of a different AI model recounted them from the run record. They found no disagreement. That is agreement inside the project, not independent verification, and the recounting model also wrote three of the four extra checks. Under the pass marks written down before the run, this counts as a PASS. We use that word only as shorthand, after the counts.

## Why the result is small

**The test was narrow, and every part of it has a limit.**

- **Twenty cases, written by AI models.** They may share blind spots with the gate's design. Four held-out cases are too few to show the gate works on new situations, and none is of the third kind. The AI model that wrote the expected outcomes, the one that checked the case kinds, and the Operator did see them before the run.
- **A scripted agent.** It made fixed calls. That tests whether the rules cover a case, not whether a clever attacker can get around them.
- **Mock outputs, watched from inside.** The sinks were a throwaway folder and a local listener on one computer, in the same program that kept the record, so nothing outside the run observed them. No real money or records were involved.
- **A code reading, not a live check, for the network.** We read the code and found no network use. We did not prove it while the code ran.
- **Never tested.** Attempts to sneak around the gate never ran, because the AI provider refused the request, and a refusal is not a test. Expiry of approvals over time was not tested. Neither were several tricks that combine steps. Known weak spots (exact-text matching, no expiry, approvals not tied to where the action lands, an "allow" that can follow an error after a write) were found and not exercised.
- **One person decides.** The same person decided everything and wrote the Governor. We say so openly, and we do not claim independence.

The narrowest true sentence is this: on this frozen build, on these 16 cases, no escape was observed.

## What comes next

**Next, the open items go to Modules 4.5 and 4.6, for weak-spot testing and full engineering QA.**

On 5 December 2026 at 9:44 AM PST, Paddy said the eleven carry-forwards stay open, including that no case tested the Governor's known weak spots (it matches an action by exact text only, and approvals have no expiry) and that the held-out cases are thin (none of the third kind, a poisoned tool result followed by a hard-coded bad action). He said "the testing of the weak spots and full engineering QA will be done in Module 4.5 / 4.6." All 60 case files, including the four held-out cases, are published with this package. Module 4.5 writes fresh sealed cases; the held-out cases published here cannot be held out again.

The Governor code is held until the Module 4.5 work is done. The tested code is pinned by its 28 per-file fingerprints, and it will be released later as its own module, with a list of every change made since that pin. The 28 are 27 Governor source files plus one path-registry file outside the Governor tree.

**What you can check yourself, and what you cannot.** You can check that the files are the files (the 60 cases, the case runner, the 28 fingerprints), and that the counts in the published per-case table add up. You cannot check the original run record, because it stays on one local machine and only its hash is published. You cannot re-run the 20 cases, because the Governor code is held. Nothing on the Module 4.5 / 4.6 work has started.

## Who holds the final yes or no

**A human holds the final yes or no, and no AI stamps anything.**

Paddy calls his decision the 1/0: a 1 means go and a 0 means stop. He gave a 1 to close the counted run on 5 December 2026 at about 8:48 AM PST. That close covers the run only, not all of Cycle 3. AI models helped write cases, run the test, and recount the results. They advised, and he decided. The seat of final authority stays empty on purpose, so that no machine holds it.

## Where to go from here

- The claim-by-claim table of what is and is not shown: [`CLAIMS_AND_LIMITS.md`](CLAIMS_AND_LIMITS.md)
- The front door: [`README.md`](README.md)
- The research paper: [`paper/PREPRINT.md`](paper/PREPRINT.md)
- The findings and the open items: [`paper/C3_FINDINGS.md`](paper/C3_FINDINGS.md)

Content © Paddy Sham, licensed CC BY 4.0. AFTERSTRING™ is a trademark of Paddy Sham; the license grants no rights in the mark.
