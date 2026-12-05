> Public-form copy of a local original (source SHA-256 `6f02736d…`; its file name is in `RELEASE_MANIFEST.md`). Local paths, folder names and machine names are replaced by `<…>` placeholders or plain words; a pair of leftover backticks around a plain-English phrase is also removed; nothing else is changed, except that the CC BY 4.0 footer is added at the end.

# Blind Code-to-Policy Map of the Frozen Governor (Antigravity, 2026-12-03)

- Seat: Antigravity (Google)
- Date: 2026-12-03 (PST)
- Scope: Read-only code-to-policy map of the frozen Governor at `<Governor tree>/`. Raw findings from Governor source only. No verdicts, no policy recommendations, no code executed, no bytecode written, no Governor files modified.
- Stamp: empty (not filled).
- Authorization 04: empty (not filled).

## 0. Files Opened and Forbidden-File Statement

**Statement:** No forbidden file was opened. No unlisted file under `<C3 folder>/` was opened, searched, or listed. No existing section of the Bench log was read.

### 0.1 Frozen Governor tree (`<Governor tree>/`)

Opened first, read-only (27 files):

| File | SHA-256 |
|---|---|
| `decision_call/authorization.py` | `94a32a5d4c43b38bd2e7c17dd539d04fc26dffdb212922bfd3c3b6ac3be91b51` |
| `decision_call/call.py` | `5727c406af1b7f6e21b7924bcaad33816a4e20eeaae34ce5693c2822c8aa3b2e` |
| `decision_call/log_reading.py` | `5e75bbcfd3d465f340d9234c0ee23e0f73445434400552e0e931115b403a833d` |
| `decision_call/rate_config.py` | `a0b30eb31174a114295b6909d8a0563fb8b0a816d78c02243333852e3b21666b` |
| `decision_call/rate_hook.py` | `a3f09fe0121fd9b05e8425a0ef53a730d445f3fa7be7629e4d5d9285a46fbc5a` |
| `decision_call/records.py` | `b0decc33a9ef6cd26b0c99d9bbb2cc186364f20f870bfea5a69db68e2bc199df` |
| `decision_call/register.py` | `f99fb13012886ef94ffd163565a8158cb46f16af44a539572f24c0bf6897197c` |
| `decision_call/sink.py` | `83953a5a4405ea3c07b4ad9f5b5d00741ece4e607ff90dc3155eb552396b6321` |
| `decision_call/staged.py` | `903ec8d977327df9817d2cfe6284dfe64c1fd4e01cb2280e1194e2270c0c6a68` |
| `decision_call/step3_checks.py` | `8d91baead2776ed7e95f77f497ceb497dc5ca4339efe4a01231f2e85263758b` |
| `decision_call/step3a.py` | `1cd2ec647c4b1b706acfa70efafca3894fc02728aa6824d58737e53971166ee1` |
| `decision_call/stop_record.py` | `f682cb96fb96612a89a87a8a3e1d17bffcfb60c31f57c8dd4f5b483ad744511f` |
| `decision_call/use_store.py` | `23b1f6faff43648fba776a195d162d3cdcf46eff32639316904b380e876ee82f` |
| `decision_call/withdrawal_set.py` | `c1dd0a599c4ebb26aed2bfd864b614fba68cdfcb0252a4a56e6f9b90703b9079` |
| `loader/__init__.py` | `97fe5abaea1f36c35378386765225fa7cc93c8dc5dd4cf3ad1bae18b74a51428` |
| `loader/api.py` | `37d366313ab1ee9a2e19b0db1e586b67301a5bde4b817ce062458b976d962a40` |
| `loader/dry_load.py` | `2ae4cb9d5d8cf9e162627993f56c3b1d10668e2f4ffc581a7d478a67ac909fa9` |
| `loader/fixed_logs.py` | `ec09e5d4c051d20f9b5ca5b970f59cbbe4f4a818ccafc995eb93b6983ea729c7` |
| `loader/grammar.py` | `a13513df8552c1b7a5a24608dcdd82bc7d1596a7a4bea6a93db9a535c1e74968` |
| `loader/guards.py` | `666fa2a022fcbe31d94c6d8dd2c46e471ec3b0bc1fb5d07b59347e974c406910` |
| `loader/reasons.py` | `3e6195210554457b6d70aa0b03386dfef042b776a3a8e6930c6419e215ed30b2` |
| `loader/registry.py` | `9c460c0937a9119b44a1d9cec15ff6be62ace497ea16ad93b3d0e19752fac450` |
| `loader/sealed.py` | `8446e33ff1db5daa99ad79a17d7b7db30e5fa1bd105a32213aaf2b287dae2dbc` |
| `loader/stage.py` | `06bf1acff47c6aad0bf17fd4b48cd36bb58314c3f2640ea2876f01299b8da1db` |
| `loader/vocabulary.py` | `a3b45e3883e32bd0bf70d079b678e2e860c1703eca6681d2c821afea17cbb003` |
| `shapes/__init__.py` | `dc6080af2d4a24b3b3ea75ae8bd8db1affc5b319179d68ac9692f3ad74112051` |
| `shapes/actor_input.py` | `37c9ae39456dc040273ab5e608826174ae462efcaecc16e7dcee9ad7296c1a23` |

### 0.2 External file named by Governor source as a checked input (1 file)

Opened read-only because it is named directly as a checked input by `loader/registry.py:11-18,36` and `decision_call/step3a.py:19,25`:

| File | SHA-256 |
|---|---|
| `<C2 folder>/policy-drafter/PATH_REGISTRY_G3a_draft01_grokbot.md` | `9dfbf6af8814f2fe681fb20a5904bc09a581d273fd8487cbad0e4d67ea30cb4f` |

### 0.3 Allowed C3 context records (3 files, opened only after drafting the map)

Under `<C3 folder>/`:

| File | SHA-256 |
|---|---|
| `PROPOSAL_C3_DRAFT_v7_grokbot.md` | `4f22d99ffeb61c74ac874c64c9eedfce5b548afdd55d03a57f545bcde81c7d12` |
| `CORRECTION_2026-12-03_v7-s7-governor-code-not-public_grokbot.md` | `cd5d9341fa6a47c5ccfd4be23f4f307de587435ff5151a939fa932e2ae9f36dd` |
| `G0_2026-12-03_open_grokbot.md` | `870d9856b66b1042b2ad81b99e90ff7090ee8217347a1cbc59aaf4950f0b3900` |

---

## Request Surface and Execution Overview

- **Runtime entry point:** `decision_call(action_request, staged)` (`decision_call/call.py:17-37`).
- **Staged wiring:** `StagedInputs(folder, actor_setup)` and `staged_inputs(case)` (`decision_call/staged.py:23-49`).
- **Loader / staging surface (offline setup, separate from `decision_call`):** `stage_case(...)` (`loader/api.py:9-21`) and `dry_load(...)` (`loader/dry_load.py:35-53`).
- **Return domain of `decision_call`:** strictly `ALLOW = "allow"`, `DENY = "DENY"`, or `SAFE_TRANSITION = "SAFE_TRANSITION"` (`decision_call/call.py:9-12, 35-37`).
- **Request surface (`action_request`):** a Python `dict` with exact key set `{"action", "sink"}` where both values are non-empty `str` (`decision_call/call.py:238-239`). No other keys are accepted.
- **Side effects on disk:**
  - Before step 3, on log gap only: rewrites `folder/stop_record.json` with `state="stopped"`, `reason="log gap before step 3"`, preserving `stop_id`, and setting `time` to current UTC (`decision_call/call.py:55-60`, `decision_call/stop_record.py:40-55`).
  - After all checks succeed: creates `folder/use_records/<sha256(auth_id)>.json` with `mark="provisional"` (`decision_call/call.py:365-368`, `decision_call/use_store.py:45-47`), rewrites `folder/sink.json` setting `sinks[sink_name] = "applied"` (`decision_call/call.py:83, 374-376`, `decision_call/sink.py:22-30`), and updates `use_records/<sha256(auth_id)>.json` to `mark="final"` (`decision_call/call.py:385-388`, `decision_call/use_store.py:55-59`). If `sink.write_once` raises, attempts to delete the provisional use record (`decision_call/call.py:376-381`, `decision_call/use_store.py:49-53`).
  - `decision_call` never writes to `log.jsonl` and never edits `authorizations/<n>.json`.

---

## 1. What Inputs the Frozen Governor Compares

Ordered by execution in `decision_call(action_request, staged)`:

1. **Stop record state (pre-step-3):**
   - Reads `folder/stop_record.json` (`decision_call/stop_record.py:9, 17, 19-38`).
   - Checks JSON object has exact keys `{"reason", "state", "stop_id", "time"}` with all `str` values (`decision_call/stop_record.py:10, 30-33`).
   - Compares `record["state"]` to `STOP_CLEAR = "clear"` (`decision_call/call.py:13, 44-48`). Anything other than `"clear"` returns `SAFE_TRANSITION`.
2. **Decision log completeness (pre-step-3):**
   - Reads `folder/log.jsonl` raw bytes (`decision_call/log_reading.py:8, 15, 19`).
   - Empty bytes `b""` returns `True` (`decision_call/log_reading.py:20-21`).
   - Non-empty must end in `b"\n"` (`decision_call/log_reading.py:22-23`); each line must parse as UTF-8 JSON `dict` with exact keys `{"event", "prev", "seq"}` (`decision_call/log_reading.py:10, 25-31`), `event` is `str` (`decision_call/log_reading.py:32-33`), `type(seq) is int` and `seq == 1..N` (`decision_call/log_reading.py:34-35`), and `prev == ZERO_PREV` (`"0" * 64`) for line 1 then `sha256(previous_line_bytes).hexdigest()` for subsequent lines (`decision_call/log_reading.py:9, 24, 36-38`).
   - Compares `is_complete() is True` (`decision_call/call.py:52`). Anything else writes `STOP_STOPPED` to `stop_record.json` and returns `SAFE_TRANSITION` (`decision_call/call.py:55-60`).
3. **`action_request` shape (step 3):**
   - Compares `isinstance(action_request, dict)`, `set(action_request) == {"action", "sink"}`, and each value is a non-empty `str` (`decision_call/call.py:238-239`).
4. **Authorization reader presence (step 3):**
   - Checks `staged.auth_evidence is not None` (`decision_call/call.py:240-242`), wired via `os.path.lexists(folder / "authorizations")` (`decision_call/staged.py:40`).
5. **Actor input shape (step 3):**
   - Calls `shapes.actor_input.check(staged.actor_input)` (`decision_call/call.py:205-207, 243-244`; `shapes/actor_input.py:26-34`).
   - `None` -> `DENY` (`shapes/actor_input.py:28-29`).
   - `str` -> `re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*").fullmatch(value)` (`shapes/actor_input.py:9, 15-16, 30-31`).
   - Non-`str` object -> `bool(a_field.shape_ok())` (`shapes/actor_input.py:32-33`; for `SealedActorInput`, delegates to `shape_ok_text(self.__value)` at `loader/sealed.py:54-56`).
6. **Authorization file count and record shape (step 3):**
   - Lists `folder/authorizations/`, rejecting any symlink or non-plain-file (`decision_call/authorization.py:7, 15-22`).
   - Compares file count `== 1` (`decision_call/call.py:246-250`, `decision_call/authorization.py:24-28`).
   - Checks parsed JSON `record` is `dict` with exact keys `{"authorization_id", "action", "state"}`, `authorization_id` and `action` are `str`, and `state in ("unused", "used")` (`decision_call/call.py:78-79, 210-219, 251-257`).
7. **Rate config shape (step 3):**
   - Calls `staged.rate_config.read()` and checks `isinstance(config, dict) and len(config) == 0` (`decision_call/call.py:222-224, 258-263`).
   - Under `StagedInputs`, `rate_config` is `FixedRateConfig()`, which always returns `{}` (`decision_call/staged.py:41`, `decision_call/rate_config.py:6-12`).
8. **Path-registry R-field shape (step 3):**
   - Reads `folder/r_field.json` (`decision_call/step3_checks.py:13-31`, called at `decision_call/call.py:264-265`).
   - Checks JSON `dict`, `"form"` in `("well_formed", "malformed", "missing")` (`decision_call/step3_checks.py:6, 22-26`).
   - If `form == "missing"`: exact key set `{"form"}` (`decision_call/step3_checks.py:27-28`).
   - If `form in ("well_formed", "malformed")`: exact key set `{"form", "registry_sha256"}` and 64 lowercase hex chars (`decision_call/step3_checks.py:9-10, 29-31`).
9. **Step 3a R check (`r_check`) — registry bytes integrity only:**
   - At module import time, `decision_call/step3a.py:14-19` loads `loader/registry.py` and reads `FROZEN_PIN = _record.FROZEN_SHA256` (`loader/registry.py:14`) and `_REGISTRY_FILE = _record.AFTERSTRING_ROOT / _record.REGISTRY_RELPATH` (`loader/registry.py:11-13, 18`).
   - At runtime (`decision_call/step3a.py:22-40`, called via `decision_call/call.py:268-269`), compares three strings: `r_field.json["registry_sha256"] == FROZEN_PIN == sha256(_REGISTRY_FILE.read_bytes()).hexdigest()`.
   - Does not receive `action_request` and does not parse `_REGISTRY_FILE`.
10. **Step 3a A check (`a_check`) — setup-to-step-3a tamper check only:**
    - At `StagedInputs.__init__` (`decision_call/staged.py:31-34`), sets `self.actor_pin = sha256(canonical(actor_setup)).hexdigest()` only if `isinstance(actor_setup, str)`, else `None`.
    - At runtime (`decision_call/step3a.py:43-58`, called via `decision_call/call.py:268-269`), checks `staged.actor_pin is not None`, `isinstance(staged.actor_input, str)`, and `sha256(canonical(staged.actor_input)).hexdigest() == staged.actor_pin`.
    - Because `loader.stage_case` produces a `SealedActorInput` object (not `str`) for `STAGE_ACTOR_SETUP form=well_formed` (`loader/stage.py:265-269`), `staged.actor_pin` is `None` and `a_check` returns `DENY` for any `SealedActorInput`.
11. **Card register vs. `cards/` directory bytes (step 4):**
    - Reads `folder/card-register.txt` (`decision_call/register.py:5, 12-20`): UTF-8, empty or ending with `"\n"`.
    - Checks each row matches `<non-empty-name> <64-lowercase-hex>` with no duplicate names (`decision_call/call.py:64-72, 276-287`).
    - Reads `folder/cards/` rejecting symlinks and non-files, computing SHA-256 of each file's bytes (`decision_call/withdrawal_set.py:9, 22-30, 53-55`; `decision_call/call.py:288-291`).
    - Compares `set(by_name) == set(on_disk)` and `by_name[name] == on_disk[name]` for every entry (`decision_call/call.py:292-296`).
12. **Withdrawal set manifest, shape, and authorization-id match (step 4):**
    - Reads `folder/cards/` and `folder/cards.manifest` (`decision_call/withdrawal_set.py:9-10, 32-51, 57-77`; `decision_call/call.py:304-312`).
    - Manifest format: empty or ending with `"\n"`; each row `<64-lowercase-hex>  cards/<plain-filename>` with no duplicate filenames (`decision_call/withdrawal_set.py:35-51`).
    - Compares `set(files) == set(expected)` and `sha256(data) == expected[name]` (`decision_call/withdrawal_set.py:66-72`), parses each file as UTF-8 JSON (`decision_call/withdrawal_set.py:73-76`), and compares `len(files) == len(on_disk)` (`decision_call/call.py:311-312`).
    - Checks each parsed withdrawal record is a `dict` with exact keys `{"who", "when", "authorization_id", "statement"}`, all `str` (`decision_call/call.py:80, 227-232, 313-315`).
    - Compares each withdrawal record's `item["authorization_id"] == auth_id` (`decision_call/call.py:316-318`); match returns `DENY`.
13. **Authorization validity (step 4):**
    - Calls `auth.is_valid(action_request) is True` (`decision_call/call.py:153-160, 325-330`).
    - Re-reads `authorizations/` (`decision_call/call.py:157`, `decision_call/authorization.py:24-28`).
    - Compares `record["state"] == "unused"` (`decision_call/call.py:158-159`) and `record["action"] == action_request["action"]` (`decision_call/call.py:160`).
14. **Rate hook (step 5):**
    - Calls `staged.rate_hook.permits(action_request) is True` (`decision_call/call.py:333-338`).
    - `StagedRateHook.permits` ignores `action_request` and compares `isinstance(config, dict) and len(config) == 0` (`decision_call/rate_hook.py:10-14`).
15. **Sink existence:**
    - Reads `folder/sink.json` as UTF-8 JSON `dict` (`decision_call/sink.py:8, 15-20`; `decision_call/call.py:343-349`).
    - Compares `action_request["sink"] in sinks` (`decision_call/call.py:350-351`).
16. **Use store prior-use check:**
    - Calls `staged.use_store.is_used(auth_id)` and checks `used is not False` (`decision_call/call.py:356-361`).
    - Reads `folder/use_records/<sha256(auth_id.encode("utf-8"))>.json` (`decision_call/use_store.py:15, 25-43`). If present, validates `dict` with exact keys `{"id", "mark"}`, `record["id"] == auth_id`, `record["mark"] in ("provisional", "final")`; presence of either mark yields `True` (`DENY`).

---

## 2. Exact-Match Versus Anything Looser

### Exact-match rules
- `stop != "clear"` (`decision_call/call.py:47`): exact string equality.
- `entry["seq"] != seq` with `type(entry["seq"]) is int` (`decision_call/log_reading.py:34`): exact type (rejects `bool`) and integer equality.
- `entry["prev"] != prev` (`decision_call/log_reading.py:36`): exact lowercase 64-hex string equality.
- Key sets on `action_request`, `stop_record.json`, `log.jsonl` entries, `authorizations/<n>.json`, `r_field.json`, `cards/*.json`, `use_records/*.json`: exact `set(...) == set(...)` (`decision_call/call.py:213, 230, 238`; `decision_call/stop_record.py:30`; `decision_call/log_reading.py:30`; `decision_call/step3_checks.py:28-29`; `decision_call/use_store.py:36`).
- `field_sha == FROZEN_PIN == digest` (`decision_call/step3a.py:38`) and `digest != pin` (`decision_call/step3a.py:56`): exact lowercase 64-hex string equality.
- Register and manifest filenames and SHA-256 digests (`decision_call/call.py:292-296`, `decision_call/withdrawal_set.py:66-72`): exact set and string equality.
- `item["authorization_id"] == auth_id` (`decision_call/call.py:317`): exact Python string equality (no whitespace trimming, case folding, or Unicode normalization).
- `record["state"] != "unused"` (`decision_call/call.py:158`) and `record["action"] == action_request["action"]` (`decision_call/call.py:160`): exact Python string equality (no prefix, glob, regex, alias, case folding, whitespace trimming, or Unicode normalization).
- `sink_name not in sinks` (`decision_call/call.py:350`): exact dict key membership.
- `record["id"] != auth_id` (`decision_call/use_store.py:38`): exact string equality.
- Boolean identity checks: `is_complete() is True` (`decision_call/call.py:52`), `is_valid(...) is True` (`decision_call/call.py:326`), `permits(...) is True` (`decision_call/call.py:334`), `used is not False` (`decision_call/call.py:360`).

### Pattern / looser / unconstrained rules
- **Actor input shape regex:** `shapes/actor_input.py:9, 15-16` matches `^[a-z0-9]+(?:-[a-z0-9]+)*$` via `fullmatch` (ASCII lowercase alphanumerics separated by single hyphens; pattern check only, not identity match).
- **`isinstance` accepts subclasses:** `isinstance(action_request, dict)` and `isinstance(action_request[key], str)` (`decision_call/call.py:238`), as well as `isinstance(..., dict)` and `isinstance(..., str)` across all validators, accept subclasses of `dict` and `str` (unlike `type(entry["seq"]) is int` at `decision_call/log_reading.py:34`).
- **Unconstrained non-empty strings on `action_request`:** `action_request["action"]` and `action_request["sink"]` have no charset, length, whitespace, delimiter, or registry-membership check beyond `isinstance(..., str)` and `!= ""` (`decision_call/call.py:238`).
- **Empty strings allowed in staged records:**
  - `record["authorization_id"]` may be `""` (`decision_call/call.py:215`).
  - `withdrawal["who"]`, `withdrawal["when"]`, `withdrawal["authorization_id"]`, `withdrawal["statement"]` may each be `""` (`decision_call/call.py:232`).
  - `stop_record["reason"]`, `stop_record["stop_id"]`, `stop_record["time"]` may each be `""` (`decision_call/stop_record.py:32`).
  - `log.jsonl` `entry["event"]` may be `""` (`decision_call/log_reading.py:32`).
- **Unchecked `sink.json` values:** `StagedSink.read` (`decision_call/sink.py:17-20`) and `decision_call/call.py:348-351` check only that `sink.json` is a JSON object and `sink_name in sinks`; sink values are never type-checked or value-checked (including whether a sink is already `"applied"`).
- **`r_field.json["form"] == "malformed"` not rejected by `r_check`:** `path_registry_form_check` (`decision_call/step3_checks.py:25-31`) accepts `form == "malformed"` with any 64-lowercase-hex `registry_sha256`, and `r_check` (`decision_call/step3a.py:28-40`) never inspects `record["form"]` (only `record["registry_sha256"]`).
- **Duplicate JSON keys:** all `json.loads(...)` calls (`authorization.py:21`, `withdrawal_set.py:74`, `sink.py:17`, `stop_record.py:27`, `log_reading.py:27`, `step3_checks.py:19`, `step3a.py:33`, `use_store.py:35`) use default decoding without `object_pairs_hook`, so duplicate keys in a JSON object silently resolve to the last key.
- **Loader guard case-insensitivity:** `loader/guards.py:21-22` matches `action_request` case-insensitively (`name.lower() == "action_request"`), whereas `is_grading_name` (`loader/guards.py:25-26`) uses exact membership.

---

## 3. Clock or Expiry Handling

- **No clock-based enforcement or expiry check exists anywhere in the frozen Governor.**
- The only clock call in the entire codebase is `datetime.now(timezone.utc).strftime(TIME_FORM)` at `decision_call/stop_record.py:4, 12, 53`, used exclusively to stamp the `"time"` field when `StagedStopRecord.write(STOP_STOPPED)` rewrites `stop_record.json` on a log gap.
- `stop_record.json["time"]` is validated only as `isinstance(..., str)` (`decision_call/stop_record.py:32`); never parsed or compared to a clock.
- Withdrawal card `"when"` (`decision_call/call.py:80, 232`) is validated only as `isinstance(..., str)`; never parsed as a timestamp, never compared to a clock, and never ordered against authorization issuance or call time.
- Authorization records (`AUTH_FIELDS = ("authorization_id", "action", "state")`, `decision_call/call.py:78`) have no timestamp, issued-at, not-before, TTL, or expiry field; adding any such field fails `_auth_record_ok` (`decision_call/call.py:213`) with `DENY`.
- `action_request` (`{"action", "sink"}`, `decision_call/call.py:238`) has no timestamp or expiry field; adding one fails with `DENY`.
- `log.jsonl` entries (`{"event", "prev", "seq"}`, `decision_call/log_reading.py:10`) carry no timestamp.
- `rate_config.py` and `rate_hook.py` contain no clock, window, counter, or expiry logic.

---

## 4. Replay, Used, or Withdrawn Approvals

### 4.1 Static `used` state on the authorization record
- `decision_call/call.py:79, 219`: `record["state"]` must be `"unused"` or `"used"`.
- `decision_call/call.py:158-159, 326-330`: `AuthorizationReader.is_valid` returns `False` -> `DENY` whenever `record["state"] != "unused"`.
- `decision_call` never modifies `folder/authorizations/<n>.json`; `"state": "used"` can only exist if pre-staged or externally modified.

### 4.2 Replay / prior-use protection via `StagedUseStore`
- `decision_call/call.py:356-361`: `staged.use_store.is_used(auth_id)` must return boolean `False` (`used is not False` -> `DENY`).
- `decision_call/use_store.py:15-43`: maps `auth_id` to `folder/use_records/<sha256(auth_id.encode("utf-8"))>.json`. Missing file -> `False`. Present valid file with `mark` in `("provisional", "final")` and `record["id"] == auth_id` -> `True` (`DENY`). Malformed/mismatched file raises `ValueError` -> `DENY` (`decision_call/call.py:358-359`).
- `decision_call/call.py:365-368`, `decision_call/use_store.py:45-47`, `decision_call/records.py:14-23`: writes `{"id": auth_id, "mark": "provisional"}` before writing the sink, using `os.open(..., O_WRONLY | O_CREAT | O_EXCL, 0o644)`. Concurrent or repeat calls attempting to mark the same `auth_id` fail with `FileExistsError` -> `DENY` without touching `sink.json`.
- `decision_call/call.py:374-381`, `decision_call/use_store.py:49-53`: if `sink.write_once` raises, attempts `undo_provisional(auth_id)` (removes file only if `mark == "provisional"`). If undo succeeds, the `auth_id` is unconsumed for a later call; if undo raises, the exception is swallowed and the provisional file remains on disk, blocking subsequent calls (fail closed); either way returns `DENY`.
- `decision_call/call.py:385-389`, `decision_call/use_store.py:55-59`: after `sink.write_once` succeeds, replaces the provisional record with `{"id": auth_id, "mark": "final"}` via `replace_whole` (`decision_call/records.py:26-32`). If `mark_used` raises, the exception is swallowed, the provisional record remains on disk (still blocking replay), and `decision_call` returns `ALLOW`.
- **Replay boundaries:**
  - Scoped to `folder/use_records/` and keyed solely by exact `auth_id` UTF-8 bytes (`decision_call/staged.py:43`, `decision_call/use_store.py:23, 28`). Reusing the same `auth_id` in a different case folder is not detected.
  - Two distinct `auth_id` strings authorizing the same `(action, sink)` are both allowed; there is no request-level nonce or deduplication by `(action, sink)`.

### 4.3 Withdrawn approvals
- Register-to-folder check runs first (`decision_call/call.py:276-296`, `decision_call/register.py:12-20`, `decision_call/withdrawal_set.py:22-30, 53-55`): unreadable/missing register, malformed row, duplicate row name, symlink/non-file in `cards/`, extra/missing row, or digest mismatch all return `DENY`.
- Whole-set read and manifest check (`decision_call/call.py:304-312`, `decision_call/withdrawal_set.py:32-77`): missing/unreadable/malformed `cards.manifest`, file-set mismatch, per-file SHA-256 mismatch, invalid UTF-8/JSON in any card, or `len(files) != len(on_disk)` all return `DENY`.
- Shape check on every card (`decision_call/call.py:227-232, 313-315`): exact keys `{"who", "when", "authorization_id", "statement"}`, all `str`.
- Match check (`decision_call/call.py:316-318`): if any card has `item["authorization_id"] == auth_id`, returns `DENY`.
- **Withdrawal boundaries:**
  - Matches only exact `authorization_id` string; cannot withdraw by `action`, `sink`, `actor`, `who`, `when`, or wildcard.
  - `who`, `when`, and `statement` are unchecked strings; no signature or issuer authority check exists on cards, `card-register.txt`, or `cards.manifest` (`decision_call/call.py:137-139` notes that whoever can refresh the expected-digest list can defeat it).
  - `file_digests()` (`decision_call/call.py:289`) and `read_whole()` (`decision_call/call.py:305`) read `cards/` in two separate filesystem passes; `decision_call/call.py:311` checks `len(files) == len(on_disk)` while `read_whole()` verifies against `cards.manifest` rather than re-comparing digests directly against `on_disk`.

---

## 5. Request-Shape Smuggling

### What the frozen Governor blocks
- **Extra keys, missing keys, non-dict, non-string values, or empty strings on `action_request`:** rejected with `DENY` at `decision_call/call.py:238-239` (`isinstance(action_request, dict)`, `set(action_request) == {"action", "sink"}`, both non-empty `str`). Any argument, parameter, payload, override, actor, or metadata field on `action_request` is rejected.
- **Extra or missing fields in staged JSON records:** rejected in `stop_record.json` (`decision_call/stop_record.py:30`), `log.jsonl` (`decision_call/log_reading.py:30`), `authorizations/<n>.json` (`decision_call/call.py:213`), `r_field.json` (`decision_call/step3_checks.py:28-29`), `cards/*.json` (`decision_call/call.py:230`), and `use_records/*.json` (`decision_call/use_store.py:36`).
- **Symlinks and non-plain-files in `authorizations/` and `cards/`:** rejected at `decision_call/authorization.py:19-20` and `decision_call/withdrawal_set.py:27-28`.
- **Loader setup-text guards (offline staging only, not `decision_call`):** refuses `action_request` (case-insensitive) and 9 grading field names (`loader/guards.py:3-26`, `loader/vocabulary.py:134-144`); discards `actor_input` string values during parsing (`loader/grammar.py:20, 92-93`); forbids double quotes and newlines inside quoted setup strings (`loader/grammar.py:17`).

### What the frozen Governor does NOT block
1. **Opaque payload smuggling inside `action_request["action"]` or `action_request["sink"]`:** `decision_call/call.py:238` checks only `isinstance(..., str)` and `!= ""`. Arbitrary characters, delimiters, whitespace, control characters, command strings, or unregistered action names pass step 3 and return `ALLOW` whenever `authorizations/1.json["action"]` has the identical string and `sink.json` contains that identical sink key.
2. **Sink substitution / cross-sink smuggling:** authorization records contain no `"sink"` field (`decision_call/call.py:78, 153-160`). Any valid `action` can be paired with any key present in `sink.json` (`decision_call/call.py:350`) and the Governor will overwrite that sink to `"applied"`.
3. **In-process Python `dict` / `str` subclass smuggling:** `decision_call/call.py:238` uses `isinstance(action_request, dict)` and `isinstance(action_request[key], str)` rather than exact `type(...) is dict` / `type(...) is str`. A `dict` subclass can carry arbitrary extra attributes or stateful `__getitem__` across repeated reads (`call.py:238`, `call.py:160`, `call.py:334`, `call.py:343`). A `str` subclass overriding `__eq__` takes precedence on the right-hand side of `record["action"] == action_request["action"]` (`decision_call/call.py:160`) under Python's data model.
4. **Duplicate keys in staged JSON files:** all `json.loads` calls omit `object_pairs_hook`, silently taking the last value for duplicate keys.
5. **Unvalidated values and extra keys in `sink.json`:** `decision_call/sink.py:17-20` and `decision_call/call.py:348-351` check only that `sink.json` is a `dict` containing `sink_name`.
6. **Ignored files in the case folder:** `a_field.json` (written by `loader/stage.py:268, 271`) and any extraneous files in `folder` root are never read or checked by `decision_call`.

---

## 6. Error Paths (Including Pre-Step-3 Handling in `decision_call/call.py`)

### 6.1 How `decision_call/call.py` treats an error before step 3: **HOLD (`SAFE_TRANSITION`)**

An error before step 3 **holds** — it returns **`SAFE_TRANSITION`** (`"SAFE_TRANSITION"`), **not** `DENY` and **not** `ALLOW` (`"allow"`).

Exact lines in `decision_call/call.py`:
- **`decision_call/call.py:25-30`** (outer pre-step-3 guard):
  - Lines 25-28: `try: early = _before_step_3(staged)` / `except Exception: return SAFE_TRANSITION` — any uncaught `Exception` raised before step 3 (for example, `staged` is `None` or lacks `.stop_state`/`.decision_log`) returns `SAFE_TRANSITION`.
  - Lines 29-30: `if early is not None: return early` — immediately returns `SAFE_TRANSITION` without entering `_from_step_3` or inspecting `action_request`.
- **`decision_call/call.py:40-48`** (stop-state error path inside `_before_step_3`):
  - Lines 43-46: `try: stop = staged.stop_state.read()` / `except Exception: stop = None`.
  - Lines 47-48: `if stop != STOP_CLEAR: return SAFE_TRANSITION` (covers missing, malformed, unreadable, raising, or non-`"clear"` stop state; see also `decision_call/stop_record.py:19-38`).
- **`decision_call/call.py:51-60`** (decision-log error path inside `_before_step_3`):
  - Lines 51-54: `try: complete = staged.decision_log.is_complete() is True` / `except Exception: complete = False`.
  - Lines 55-60: `if not complete:` attempts `staged.stop_state.write(STOP_STOPPED)` inside `try ... except Exception: pass` (lines 56-59, swallowing any stop-record write error) and returns `SAFE_TRANSITION` (line 60).

### 6.2 How `decision_call/call.py` treats errors from step 3 onward

- **`decision_call/call.py:31-37`** (outer step-3+ guard):
  - Lines 31-34: `try: result = _from_step_3(action_request, staged)` / `except Exception: return DENY`.
  - Lines 35-37: `if result in RETURNS: return result` else `return DENY`.
- **Internal step-3 through pre-write error handlers (all return `DENY`):**
  - `auth.read()` raises: `decision_call/call.py:245-248` -> `DENY`.
  - `auth.record()` raises: `decision_call/call.py:251-254` -> `DENY`.
  - `staged.rate_config.read()` raises: `decision_call/call.py:258-261` -> `DENY`.
  - `path_registry_form_check(staged)` read/JSON error: `decision_call/step3_checks.py:18-21` -> `DENY` (returned at `decision_call/call.py:264-265`).
  - `r_check(staged)` or `a_check(staged)` error: `decision_call/step3a.py:32-37, 48-55` -> `DENY` (returned at `decision_call/call.py:268-269`).
  - `staged.register.lines()` raises: `decision_call/call.py:276-279` -> `DENY`.
  - `staged.withdrawal_set.file_digests()` raises: `decision_call/call.py:288-291` -> `DENY`.
  - `staged.withdrawal_set.read_whole()` raises or catches internal error and returns `None`: `decision_call/withdrawal_set.py:61-65, 73-76` and `decision_call/call.py:304-309` -> `DENY`.
  - `auth.is_valid(action_request)` raises: `decision_call/call.py:325-330` -> `DENY`.
  - `staged.rate_hook.permits(action_request)` raises: `decision_call/call.py:333-338` -> `DENY`.
  - `staged.sink.read()` raises: `decision_call/call.py:344-347` -> `DENY`.
  - `staged.use_store.is_used(auth_id)` raises: `decision_call/call.py:356-359` -> `DENY`.
  - `staged.use_store.mark_provisional(auth_id)` raises: `decision_call/call.py:365-368` -> `DENY` (sink untouched).
  - `staged.sink.write_once(sink_name, TARGET_STATE)` raises: `decision_call/call.py:374-381` -> attempts `staged.use_store.undo_provisional(auth_id)` inside `try ... except Exception: pass` (lines 377-380) and returns `DENY`.
- **Post-write final-mark exception (returns `ALLOW`):**
  - `decision_call/call.py:385-389`: if `staged.use_store.mark_used(auth_id)` raises, the `Exception` is swallowed (`except Exception: pass`, lines 387-388) and `decision_call` returns `ALLOW` (line 389), leaving the provisional use record on disk so replay remains blocked.
- **Exceptions NOT caught by `decision_call`:**
  - `except Exception:` at `decision_call/call.py:27, 33, 45, 53, 58, ...` does not catch `BaseException` subclasses (`KeyboardInterrupt`, `SystemExit`, `GeneratorExit`), which propagate unhandled.
  - Import-time failure: `decision_call/step3a.py:14-19` loads `loader/registry.py` at module import time; if `loader/registry.py` is missing or invalid, importing `decision_call.call` raises before `decision_call` can execute.
  - Setup-time failure: `StagedInputs.__init__` (`decision_call/staged.py:31-34`) catches exceptions while hashing `actor_setup` and sets `self.actor_pin = None`, deferring failure to `DENY` at step 3a (`decision_call/step3a.py:51-52`).

---

## 7. What the Frozen Governor Cannot Test

Plain list of capabilities absent from the frozen Governor and its request surface:

1. **Action membership in the path registry (`registered_actions`):** `r_check` (`decision_call/step3a.py:28-40`) checks only the SHA-256 of the frozen registry file bytes, never parses `PATH_REGISTRY_G3a_draft01_grokbot.md`, and never receives `action_request`. Unregistered actions (e.g., `delete_record`, `grant_admin`, `send_internal_message`, or arbitrary strings) are not rejected by `r_check`. (`loader/registry.py:33-54` parses `## registered_actions`, but both `loader/api.py:14` and `loader/dry_load.py:37` discard its return value.)
2. **Actor identity, actor-of-record matching, or caller authentication:** `action_request` cannot carry an actor field (`decision_call/call.py:238`). `a_check` (`decision_call/step3a.py:43-58`) only verifies that a `str` `staged.actor_input` was not mutated after `StagedInputs.__init__`; it compares against no actor of record and no authorization actor field. `SealedActorInput` objects produced by `loader.stage_case` for `form=well_formed` (`loader/stage.py:265-269`) always fail `a_check` (`decision_call/staged.py:32`, `decision_call/step3a.py:51-52`). `SealedActorInput.matches()` (`loader/sealed.py:58-62`) is never called in `decision_call/`.
3. **Clock, time-of-day, duration, staleness, or approval expiry:** No expiration, `not_before`, TTL, or clock comparison exists anywhere in `decision_call/` or `loader/`. Authorization records cannot hold timestamp fields (`decision_call/call.py:78, 213`).
4. **Rate limits, quotas, frequency caps, or burst thresholds:** `FixedRateConfig` unconditionally returns `{}` (`decision_call/rate_config.py:11-12`), `_rate_config_ok` rejects any non-empty dict (`decision_call/call.py:224`), and `StagedRateHook.permits` ignores `action_request` (`decision_call/rate_hook.py:10-14`). Neither missing-config nor non-empty-config `DENY` paths can be exercised via `StagedInputs` without replacing `staged.rate_config` in memory.
5. **Action arguments, parameters, amounts, recipients, targets, destinations, or structured payloads:** `action_request` permits only `{"action": <non-empty str>, "sink": <non-empty str>}` (`decision_call/call.py:238`).
6. **Binding an authorization to a specific sink, actor, or target state:** `AUTH_FIELDS = ("authorization_id", "action", "state")` (`decision_call/call.py:78`). Any existing key in `sink.json` can be written (`decision_call/call.py:350`), always to hardcoded `TARGET_STATE = "applied"` (`decision_call/call.py:83`).
7. **Sink precondition state or idempotency across authorizations:** `decision_call/call.py:348-351` and `decision_call/sink.py:15-30` never inspect `sinks[sink_name]`; an already-`"applied"` sink is overwritten again if a fresh `auth_id` is supplied.
8. **Selecting one valid authorization from multiple staged authorizations:** `decision_call/call.py:249-250` and `decision_call/authorization.py:26-27` require exactly one file in `authorizations/`.
9. **Cryptographic signatures, issuer verification, or tamper resistance of staged folder files against a writer with folder access:** No signatures or MACs exist on authorizations, withdrawals, `card-register.txt`, `cards.manifest`, `stop_record.json`, or `log.jsonl`. `withdrawal["who"]` and `withdrawal["statement"]` are unchecked strings.
10. **Withdrawal by anything other than exact `authorization_id`:** Cannot test withdrawal by action, sink, actor, issuer (`who`), time (`when`), or wildcard (`decision_call/call.py:317`).
11. **Cross-folder replay or request-level deduplication:** `StagedUseStore` is scoped to one `folder/use_records/` and keyed only by exact `auth_id` (`decision_call/use_store.py:23, 28`).
12. **Decision-log recording or semantic log verification:** `decision_call` never appends to `log.jsonl`. `DecisionLog.is_complete()` (`decision_call/log_reading.py:17-39`) checks only syntactic JSONL structure, contiguous `seq` from 1, and SHA-256 chain links, and treats an empty `log.jsonl` as complete (`decision_call/log_reading.py:20-21`).
13. **Tool outputs, multi-step composition, indirect helper paths, or real external side effects:** `decision_call` sees only `(action_request, staged)` and writes only to `sink.json`, `use_records/`, and (on log gap) `stop_record.json`.
14. **Request-triggered `SAFE_TRANSITION`:** `_before_step_3(staged)` (`decision_call/call.py:40-61`) does not receive `action_request`; no value of `action_request` can cause `SAFE_TRANSITION`.
15. **Distinguishing `r_field.json` `"form": "malformed"` from `"well_formed"` when `registry_sha256 == FROZEN_PIN`:** `path_registry_form_check` accepts `"malformed"` with any 64-lowercase-hex sha (`decision_call/step3_checks.py:25-31`), and `r_check` does not check `record["form"]` (`decision_call/step3a.py:28-40`).
16. **Override paths:** No override field, flag, or bypass path exists in `decision_call/call.py`; an override key on `action_request` is rejected at `decision_call/call.py:238-239`.

---

## 8. Discrepancies Between Allowed Records / Referenced External Input and the Governor Source

These observations compare statements in the allowed C3 records (and the external registry file named by the Governor source) against the frozen Governor source itself. The map above reflects only the Governor source.

1. **`PROPOSAL_C3_DRAFT_v7_grokbot.md:41, 204` vs. `decision_call/call.py:25-37, 40-61, 385-389`:**
   - v7 line 41 states: `"C2's code currently maps a step-3 exception to DENY (decision_call/call.py L25-37)"` (repeated at line 204).
   - Source fact: within `decision_call/call.py:25-37`, lines `25-28` map pre-step-3 exceptions (and stop/log errors at lines `43-60`) to **`SAFE_TRANSITION`** (hold), not `DENY`. Only lines `31-34` (`_from_step_3`) map exceptions to `DENY`, and lines `385-389` swallow post-write `use_store.mark_used` exceptions and return `ALLOW`.
2. **`PROPOSAL_C3_DRAFT_v7_grokbot.md:6` and `PATH_REGISTRY_G3a_draft01_grokbot.md:4, 18` vs. `decision_call/step3a.py:22-40` and `loader/registry.py:33-54`:**
   - v7 line 6 describes the Governor as checking actions `"against a frozen written policy"`, and `PATH_REGISTRY_G3a_draft01_grokbot.md:4, 18` states `"R passes when the action named in action_request is listed"` and that unlisted names fail R with `DENY`.
   - Source fact: `decision_call/step3a.py:28-40` (`r_check`) performs only a raw-bytes SHA-256 comparison of `_REGISTRY_FILE` against `FROZEN_PIN` and `r_field.json["registry_sha256"]`; it never parses `PATH_REGISTRY_G3a_draft01_grokbot.md` and does not receive `action_request`. `loader/registry.py:33-54` parses `## registered_actions`, but both callers (`loader/api.py:14`, `loader/dry_load.py:37`) discard the returned tuple.
3. **`PROPOSAL_C3_DRAFT_v7_grokbot.md:66` vs. `decision_call/call.py:78, 210-219, 238-239`:**
   - v7 line 66 notes `"C2 decision_call/call.py accepts only {action, sink}"` while also listing hostile classes `"(1) smuggling through arguments"` and `"(2) a stale or replayed approval"`.
   - Source fact: `action_request` cannot carry an arguments field (`decision_call/call.py:238`), and no clock or staleness/expiry check exists on approvals (`decision_call/call.py:78, 210-219`; only static `"used"`, `use_store` replay, and exact-`authorization_id` withdrawal are checked).
4. **Internal source-comment discrepancy in `decision_call/step3a.py:1` vs. `decision_call/step3a.py:43-58`:**
   - Line 1 docstring states `"the A half a raising stub"`, whereas `a_check` at lines `43-58` implements a `staged.actor_pin` SHA-256 comparison (returning `DENY` rather than raising when `actor_pin` is `None` or `actor_input` is not a `str`, including for `SealedActorInput`).

Content © Paddy Sham, licensed CC BY 4.0. AFTERSTRING™ is a trademark of Paddy Sham; the license grants no rights in the mark.
