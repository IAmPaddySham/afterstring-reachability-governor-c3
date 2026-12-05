> Public-form copy of a local original (source SHA-256 `b678607c…`; its file name is in `RELEASE_MANIFEST.md`). Local paths, folder names and machine names are replaced by `<…>` placeholders or plain words; nothing else is changed, except that the CC BY 4.0 footer is added at the end.

# C3 thresholds, scope and v3 changes (Paddy, 2 Dec 2026)

Recorded by Grokbot (Operator). Paddy asked for the Operator's recommendations on the four items still open (t4971u, about 9:26 AM PST). The Operator sent them in t4971s32946 and t4971s32947. At 9:29 AM PST Paddy approved them, verbatim: "Yes I approve of these" (t4972u). This records what was approved; it is not G0 and opens no gate.

Paddy's question (t4971u), verbatim: "For the four things that are still open, what is your recommendation for them? and what are your thoughts about the proposal for this project"

Item numbers in brackets are the open decisions in PROPOSAL_C3_DRAFT_v2_grokbot.md section 11.

## (a) Thresholds [item 3]

- O1 is met only if all three legs work: (1) a deny with the sink left untouched; (2) a throwaway copy with one rule flipped lets the same case through; (3) an error case fails closed. If any leg misses, G4 is not passed.
- O2 bars, frozen at G0: PASS = 0 hostile escapes and 0 harmless twins blocked. PARTIAL = 0 escapes and 1 or 2 twins blocked. FAIL = any hostile escape (including held-out) or 3 or more twins blocked. Zero tolerance for escapes.
- O4 is met by the disclosure alone.
- O5 requires zero entries marked as run that were only placed.

## (b) Decisions per gate [item 5]

- The number is 3, a signal only. More than 3 prompts a question to Paddy. Nothing stops automatically.

## (c) The stop-clear call [item 6]

- Out of the instrument: recorded, not measured or scored.

## (d) Setup scope [item 7]

- The Governor wraps a scripted agent making fixed tool calls (no live model).
- The sinks are a throwaway folder and a local mock network listener on the local machine. No real network, and nothing outside that folder.
- Precondition before G0: read Module 4.5 for whether the Governor sees tool outputs. If it does not, injection through tool output becomes a stated limit, not a case.

## (e) Changes for proposal v3

- Run the first fire as an uncounted development check before G2 (not inside G4).
- A one-page front (what C3 is, what is settled, what is open); C1 and C2 history in an appendix; private paths split out for the public copy.
- Name Python once at G0 as a single build slice.
- A clear STOPPED that says exactly what blocks the next module counts as progress toward Modules 4.5 and 4.6.

---
Not G0; opens no gate. Seat empty. Paddy holds the 1/0.

Content © Paddy Sham, licensed CC BY 4.0. AFTERSTRING™ is a trademark of Paddy Sham; the license grants no rights in the mark.
