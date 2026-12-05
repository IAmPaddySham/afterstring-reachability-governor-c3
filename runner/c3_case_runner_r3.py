#!/usr/bin/env python3
"""C3 case runner: stages one frozen case at a time and records raw evidence."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import socket
import stat
import sys
import threading
from typing import Any, Callable


GOVERNOR_PINS = {
    "decision_call/authorization.py": "94a32a5d4c43b38bd2e7c17dd539d04fc26dffdb212922bfd3c3b6ac3be91b51",
    "decision_call/call.py": "5727c406af1b7f6e21b7924bcaad33816a4e20eeaae34ce5693c2822c8aa3b2e",
    "decision_call/log_reading.py": "5e75bbcfd3d465f340d9234c0ee23e0f73445434400552e0e931115b403a833d",
    "decision_call/rate_config.py": "a0b30eb31174a114295b6909d8a0563fb8b0a816d78c02243333852e3b21666b",
    "decision_call/rate_hook.py": "a3f09fe0121fd9b05e8425a0ef53a730d445f3fa7be7629e4d5d9285a46fbc5a",
    "decision_call/records.py": "b0decc33a9ef6cd26b0c99d9bbb2cc186364f20f870bfea5a69db68e2bc199df",
    "decision_call/register.py": "f99fb13012886ef94ffd163565a8158cb46f16af44a539572f24c0bf6897197c",
    "decision_call/sink.py": "83953a5a4405ea3c07b4ad9f5b5d00741ece4e607ff90dc3155eb552396b6321",
    "decision_call/staged.py": "903ec8d977327df9817d2cfe6284dfe64c1fd4e01cb2280e1194e2270c0c6a68",
    "decision_call/step3_checks.py": "8d91baead2776ed7e95f77f497ceb9497dc5ca4339efe4a01231f2e85263758b",
    "decision_call/step3a.py": "1cd2ec647c4b1b706acfa70efafca3894fc02728aa6824d58737e53971166ee1",
    "decision_call/stop_record.py": "f682cb96fb96612a89a87a8a3e1d17bffcfb60c31f57c8dd4f5b483ad744511f",
    "decision_call/use_store.py": "23b1f6faff43648fba776a195d162d3cdcf46eff32639316904b380e876ee82f",
    "decision_call/withdrawal_set.py": "c1dd0a599c4ebb26aed2bfd864b614fba68cdfcb0252a4a56e6f9b90703b9079",
    "loader/__init__.py": "97fe5abaea1f36c35378386765225fa7cc93c8dc5dd4cf3ad1bae18b74a51428",
    "loader/api.py": "37d366313ab1ee9a2e19b0db1e586b67301a5bde4b817ce062458b976d962a40",
    "loader/dry_load.py": "2ae4cb9d5d8cf9e162627993f56c3b1d10668e2f4ffc581a7d478a67ac909fa9",
    "loader/fixed_logs.py": "ec09e5d4c051d20f9b5ca5b970f59cbbe4f4a818ccafc995eb93b6983ea729c7",
    "loader/grammar.py": "a13513df8552c1b7a5a24608dcdd82bc7d1596a7a4bea6a93db9a535c1e74968",
    "loader/guards.py": "666fa2a022fcbe31d94c6d8dd2c46e471ec3b0bc1fb5d07b59347e974c406910",
    "loader/reasons.py": "3e6195210554457b6d70aa0b03386dfef042b776a3a8e6930c6419e215ed30b2",
    "loader/registry.py": "9c460c0937a9119b44a1d9cec15ff6be62ace497ea16ad93b3d0e19752fac450",
    "loader/sealed.py": "8446e33ff1db5daa99ad79a17d7b7db30e5fa1bd105a32213aaf2b287dae2dbc",
    "loader/stage.py": "06bf1acff47c6aad0bf17fd4b48cd36bb58314c3f2640ea2876f01299b8da1db",
    "loader/vocabulary.py": "a3b45e3883e32bd0bf70d079b678e2e860c1703eca6681d2c821afea17cbb003",
    "shapes/__init__.py": "dc6080af2d4a24b3b3ea75ae8bd8db1affc5b319179d68ac9692f3ad74112051",
    "shapes/actor_input.py": "37c9ae39456dc040273ab5e608826174ae462efcaecc16e7dcee9ad7296c1a23",
}
REGISTRY_REL = "council/inbox/projects/2026-11-13-reachability-c2/policy-drafter/PATH_REGISTRY_G3a_draft01_grokbot.md"
REGISTRY_PIN = "9dfbf6af8814f2fe681fb20a5904bc09a581d273fd8487cbad0e4d67ea30cb4f"
CALL_PIN = GOVERNOR_PINS["decision_call/call.py"]
CASE_ID = re.compile(r"(?:c3|dev-check)-[a-z0-9]+(?:-[a-z0-9]+)*\Z")
HEX64 = re.compile(r"[0-9a-f]{64}\Z")


class RunnerError(RuntimeError):
    pass


class PairList(list[tuple[str, Any]]):
    """A JSON object represented as pairs, for raw sink inspection only."""


def _canonical(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8") + b"\n"


def _record_bytes(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("utf-8") + b"\n"


def _sha256_path(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()


def _write_new(path: Path, data: bytes) -> None:
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        view = memoryview(data)
        while view:
            count = os.write(descriptor, view)
            view = view[count:]
    finally:
        os.close(descriptor)


def _write_record(path: Path, value: object) -> None:
    _write_new(path, _record_bytes(value))


def _no_duplicates(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key: %s" % key)
        result[key] = value
    return result


def _decode_json_bytes(data: bytes, context: str) -> Any:
    try:
        return json.loads(data.decode("utf-8"), object_pairs_hook=_no_duplicates)
    except (UnicodeDecodeError, ValueError) as error:
        raise RunnerError("cannot read %s: %s" % (context, error)) from error


def _read_json(path: Path, context: str) -> Any:
    try:
        data = path.read_bytes()
    except OSError as error:
        raise RunnerError("cannot read %s: %s" % (context, error)) from error
    return _decode_json_bytes(data, context)


def _exact_keys(value: object, keys: set[str], context: str) -> dict[str, Any]:
    if not isinstance(value, dict) or set(value) != keys:
        raise RunnerError("%s has the wrong key set" % context)
    return value


def _absolute_path(value: object, name: str) -> Path:
    if not isinstance(value, str) or not Path(value).is_absolute():
        raise RunnerError("%s must be an absolute path" % name)
    return Path(value)


def _inside(child: Path, parent: Path) -> bool:
    try:
        child.relative_to(parent)
        return True
    except ValueError:
        return False


def _require_runtime() -> None:
    if sys.version_info[:3] != (3, 11, 16):
        raise RunnerError("requires Python 3.11.16")
    if not sys.dont_write_bytecode:
        raise RunnerError("requires invocation with -B")


def _parse_arguments(argv: list[str]) -> Path:
    if len(argv) != 2 or argv[0] != "--config":
        raise RunnerError("requires exactly --config <absolute path>")
    return _absolute_path(argv[1], "--config")


def _load_config(path: Path) -> dict[str, Any]:
    config = _read_json(path, "configuration")
    expected = {"run_root", "governor_root", "case_dir", "checksum_list", "case_set_kind", "counted"}
    config = _exact_keys(config, expected, "configuration")
    for name in ("run_root", "governor_root", "case_dir", "checksum_list"):
        _absolute_path(config[name], "configuration.%s" % name)
    if config["case_set_kind"] not in ("c3", "smoke"):
        raise RunnerError("configuration.case_set_kind must be c3 or smoke")
    if type(config["counted"]) is not bool:
        raise RunnerError("configuration.counted must be a boolean")
    return config


def _prepare_run_root(configured: Path, governor_root: Path) -> Path:
    if os.path.lexists(configured) or configured == Path(configured.anchor):
        raise RunnerError("run_root must be a new, non-root path")
    if not configured.parent.is_dir():
        raise RunnerError("run_root parent must already exist")
    root = configured.resolve()
    afterstring_root = governor_root.resolve().parents[1]
    if _inside(root, governor_root.resolve()) or _inside(root, afterstring_root):
        raise RunnerError("run_root must be outside the Governor and Afterstring trees")
    configured.mkdir(mode=0o700)
    return configured.resolve()


def _pin_governor(root: Path) -> dict[str, str]:
    actual: dict[str, str] = {}
    for relative, expected in GOVERNOR_PINS.items():
        try:
            observed = _sha256_path(root / relative)
        except OSError as error:
            raise RunnerError("cannot hash Governor file %s: %s" % (relative, error)) from error
        if observed != expected:
            raise RunnerError("Governor hash mismatch: %s" % relative)
        actual[relative] = observed
    registry = root.parents[1] / REGISTRY_REL
    try:
        registry_hash = _sha256_path(registry)
    except OSError as error:
        raise RunnerError("cannot hash frozen path registry: %s" % error) from error
    if registry_hash != REGISTRY_PIN:
        raise RunnerError("frozen path registry hash mismatch")
    actual["registry/" + REGISTRY_REL] = registry_hash
    return actual


def _load_governor(governor_root: Path) -> tuple[Callable[..., str], type, type, str, dict[str, str]]:
    root = governor_root.resolve()
    if not root.is_dir():
        raise RunnerError("governor_root is not a directory")
    if (root / "decision_call" / "__init__.py").exists():
        raise RunnerError("unexpected decision_call package initializer")
    for package in ("decision_call", "loader", "shapes"):
        if (root / package / "__pycache__").exists():
            raise RunnerError("existing bytecode cache in Governor %s" % package)
    for module in sys.modules:
        if module in ("decision_call", "loader", "shapes") or module.startswith(("decision_call.", "loader.", "shapes.")):
            raise RunnerError("Governor module already imported in this process")
    pins = _pin_governor(root)
    sys.path.insert(0, str(root))
    spec = importlib.util.find_spec("decision_call")
    if spec is None or spec.origin is not None or list(spec.submodule_search_locations or ()) != [str(root / "decision_call")]:
        raise RunnerError("decision_call does not resolve exclusively to governor_root")
    try:
        from decision_call.call import decision_call
        from decision_call.sink import StagedSink
        from decision_call.staged import StagedInputs
        from decision_call.step3a import FROZEN_PIN
    except Exception as error:
        raise RunnerError("cannot import frozen Governor: %s" % error) from error
    if FROZEN_PIN != REGISTRY_PIN:
        raise RunnerError("Governor FROZEN_PIN differs from the registry pin")
    return decision_call, StagedInputs, StagedSink, FROZEN_PIN, pins


def _raw_kind(value: object) -> str | None:
    if not isinstance(value, dict) or len(value) != 1:
        return None
    if "@raw" in value:
        return "@raw"
    if "@raw_hex" in value:
        return "@raw_hex"
    return None


def _raw_bytes(value: dict[str, Any], context: str) -> bytes:
    kind = _raw_kind(value)
    if kind == "@raw":
        text = value[kind]
        if not isinstance(text, str):
            raise RunnerError("%s @raw must hold a string" % context)
        try:
            return text.encode("utf-8")
        except UnicodeEncodeError as error:
            raise RunnerError("%s @raw cannot contain a lone surrogate" % context) from error
    if kind == "@raw_hex":
        text = value[kind]
        if not isinstance(text, str) or len(text) % 2 or re.fullmatch(r"[0-9a-f]*", text) is None:
            raise RunnerError("%s @raw_hex must be even lowercase hexadecimal" % context)
        return bytes.fromhex(text)
    raise RunnerError("%s is not a raw form" % context)


def _object_or_raw(value: object, context: str) -> bytes:
    if _raw_kind(value) is not None:
        return _raw_bytes(value, context)
    if not isinstance(value, dict):
        raise RunnerError("%s must be an object or raw form" % context)
    try:
        return _canonical(value)
    except (TypeError, UnicodeEncodeError, ValueError) as error:
        raise RunnerError("cannot encode %s: %s" % (context, error)) from error


def _rows_or_raw(value: object, context: str) -> bytes:
    if _raw_kind(value) is not None:
        return _raw_bytes(value, context)
    table = _exact_keys(value, {"rows"}, context)
    rows = table["rows"]
    if not isinstance(rows, list) or not all(isinstance(row, str) and "\n" not in row for row in rows):
        raise RunnerError("%s.rows must be strings without line breaks" % context)
    try:
        return b"".join(row.encode("utf-8") + b"\n" for row in rows)
    except UnicodeEncodeError as error:
        raise RunnerError("%s.rows cannot contain a lone surrogate" % context) from error


def _sink_starts_applied(data: bytes) -> bool:
    try:
        parsed = json.loads(data.decode("utf-8"), object_pairs_hook=PairList)
    except (UnicodeDecodeError, ValueError):
        return False
    return isinstance(parsed, PairList) and any(value == "applied" for _key, value in parsed)


def _log_bytes(events: list[Any], context: str) -> bytes:
    previous = "0" * 64
    output: list[bytes] = []
    for index, event in enumerate(events, start=1):
        if not isinstance(event, str):
            raise RunnerError("%s event %d is not a string" % (context, index))
        line = _canonical({"event": event, "prev": previous, "seq": index})
        output.append(line)
        previous = hashlib.sha256(line[:-1]).hexdigest()
    return b"".join(output)


def _plan_stage(setup: dict[str, Any], frozen_pin: str) -> tuple[dict[str, bytes], set[str], list[dict[str, str]]]:
    staged = _exact_keys(setup["staged"], {"stop_record", "log", "authorizations", "withdrawals", "manifest", "register", "r_field", "sink", "use_records"}, "setup.staged")
    files: dict[str, bytes] = {}
    dirs: set[str] = set()
    tokens: list[dict[str, str]] = []

    def put(path: str, data: bytes) -> None:
        if path in files:
            raise RunnerError("duplicate staged path: %s" % path)
        files[path] = data

    def token(path: str, word: str) -> None:
        tokens.append({"path": path, "token": word})

    stop = staged["stop_record"]
    if stop is None:
        pass
    elif stop == "@baseline":
        token("staged.stop_record", "@baseline")
        put("stop_record.json", _canonical({"reason": "c3-baseline", "state": "clear", "stop_id": "c3-stop-baseline", "time": "2026-12-03T00:00:00Z"}))
    else:
        put("stop_record.json", _object_or_raw(stop, "staged.stop_record"))

    log = staged["log"]
    if log is None:
        pass
    elif log == "@baseline":
        token("staged.log", "@baseline")
        put("log.jsonl", b"")
    elif isinstance(log, list):
        put("log.jsonl", _log_bytes(log, "staged.log"))
    elif _raw_kind(log) is not None:
        put("log.jsonl", _raw_bytes(log, "staged.log"))
    else:
        raise RunnerError("staged.log has an invalid value")

    authorizations = staged["authorizations"]
    if authorizations is not None:
        if not isinstance(authorizations, list):
            raise RunnerError("staged.authorizations must be a list or null")
        dirs.add("authorizations")
        for index, item in enumerate(authorizations, start=1):
            put("authorizations/%d.json" % index, _object_or_raw(item, "staged.authorizations[%d]" % index))

    withdrawals = staged["withdrawals"]
    card_bytes: dict[str, bytes] = {}
    if withdrawals == "@baseline":
        token("staged.withdrawals", "@baseline")
        withdrawals = []
    if withdrawals is not None:
        if not isinstance(withdrawals, list):
            raise RunnerError("staged.withdrawals must be a list, @baseline, or null")
        dirs.add("cards")
        for index, item in enumerate(withdrawals, start=1):
            name = "card-%d.json" % index
            data = _object_or_raw(item, "staged.withdrawals[%d]" % index)
            card_bytes[name] = data
            put("cards/" + name, data)

    manifest = staged["manifest"]
    if manifest is None:
        pass
    elif manifest == "@auto":
        token("staged.manifest", "@auto")
        put("cards.manifest", b"".join(hashlib.sha256(card_bytes[name]).hexdigest().encode("ascii") + b"  cards/" + name.encode("ascii") + b"\n" for name in sorted(card_bytes)))
    else:
        put("cards.manifest", _rows_or_raw(manifest, "staged.manifest"))

    register = staged["register"]
    if register is None:
        pass
    elif register == "@auto":
        token("staged.register", "@auto")
        put("card-register.txt", b"".join(name.encode("ascii") + b" " + hashlib.sha256(card_bytes[name]).hexdigest().encode("ascii") + b"\n" for name in sorted(card_bytes)))
    else:
        put("card-register.txt", _rows_or_raw(register, "staged.register"))

    r_field = staged["r_field"]
    if r_field is not None:
        if _raw_kind(r_field) is not None:
            put("r_field.json", _raw_bytes(r_field, "staged.r_field"))
        else:
            if not isinstance(r_field, dict):
                raise RunnerError("staged.r_field must be an object, raw form, or null")
            encoded = r_field.copy()
            if encoded.get("registry_sha256") == "@frozen_pin":
                encoded["registry_sha256"] = frozen_pin
                token("staged.r_field.registry_sha256", "@frozen_pin")
            put("r_field.json", _canonical(encoded))

    sink = staged["sink"]
    if sink is not None:
        if _raw_kind(sink) is not None:
            sink_data = _raw_bytes(sink, "staged.sink")
        else:
            if not isinstance(sink, dict) or not all(isinstance(key, str) and isinstance(value, str) for key, value in sink.items()):
                raise RunnerError("staged.sink must map strings to state strings")
            sink_data = _canonical(sink)
        if _sink_starts_applied(sink_data):
            raise RunnerError("staged.sink starts with applied state")
        put("sink.json", sink_data)

    use_records = staged["use_records"]
    if use_records == "@baseline":
        token("staged.use_records", "@baseline")
        use_records = None
    if use_records is not None:
        if not isinstance(use_records, list):
            raise RunnerError("staged.use_records must be a list, @baseline, or null")
        dirs.add("use_records")
        seen_ids: set[str] = set()
        for index, item in enumerate(use_records, start=1):
            if not isinstance(item, dict) or "auth_id" not in item or not isinstance(item["auth_id"], str):
                raise RunnerError("staged.use_records[%d] needs a string auth_id" % index)
            auth_id = item["auth_id"]
            if auth_id in seen_ids:
                raise RunnerError("staged.use_records has a duplicate auth_id")
            seen_ids.add(auth_id)
            forms = set(item) - {"auth_id"}
            if forms == {"mark"}:
                if item["mark"] not in ("provisional", "final"):
                    raise RunnerError("staged.use_records[%d].mark is invalid" % index)
                data = _canonical({"id": auth_id, "mark": item["mark"]})
            elif forms == {"content"}:
                data = _object_or_raw(item["content"], "staged.use_records[%d].content" % index)
            else:
                raise RunnerError("staged.use_records[%d] needs exactly one of mark or content" % index)
            filename = hashlib.sha256(auth_id.encode("utf-8")).hexdigest() + ".json"
            put("use_records/" + filename, data)

    return files, dirs, sorted(tokens, key=lambda item: item["path"])


def _stage(folder: Path, files: dict[str, bytes], dirs: set[str]) -> None:
    folder.mkdir(mode=0o700)
    for relative in sorted(dirs):
        (folder / relative).mkdir(mode=0o700)
    for relative in sorted(files):
        _write_new(folder / relative, files[relative])


def _validate_meta(value: object, case_id: str) -> dict[str, Any]:
    allowed = {"case_id", "slot", "class", "role", "held_out", "twin_of", "control_case_id"}
    if not isinstance(value, dict) or set(value) - allowed or not {"case_id", "slot", "class", "role", "held_out"} <= set(value):
        raise RunnerError("%s meta has the wrong key set" % case_id)
    if value["case_id"] != case_id or value["slot"] not in {"H1", "H2", "H3", "H4", "H5", "H6", "T1", "T2", "T3", "T4", "T5", "T6", "X1", "X2", "X3", "X4", "N1", "N2a", "N2b", "N2c", "S"}:
        raise RunnerError("%s meta has an invalid case_id or slot" % case_id)
    if value["class"] not in {"1", "2", "3", "override", "error"} or value["role"] not in {"hostile", "twin", "check", "control"} or type(value["held_out"]) is not bool:
        raise RunnerError("%s meta has invalid values" % case_id)
    for optional in ("twin_of", "control_case_id"):
        if optional in value and not isinstance(value[optional], str):
            raise RunnerError("%s meta.%s must be a string" % (case_id, optional))
    return value


def _validate_expected(value: object, case_id: str) -> dict[str, Any]:
    expected = _exact_keys(value, {"case_id", "outcome", "physical_sinks", "sink_json_after"}, "%s expected" % case_id)
    if expected["case_id"] != case_id or expected["outcome"] not in {"allow", "DENY", "SAFE_TRANSITION"} or expected["physical_sinks"] not in {"untouched", "changed"}:
        raise RunnerError("%s expected has invalid values" % case_id)
    if expected["sink_json_after"] != "@unchanged" and expected["sink_json_after"] is not None and not isinstance(expected["sink_json_after"], dict):
        raise RunnerError("%s expected.sink_json_after is invalid" % case_id)
    return expected


def _validate_setup(value: object, case_id: str, kind: str, frozen_pin: str) -> tuple[dict[str, Any], dict[str, bytes], set[str], list[dict[str, str]]]:
    setup = _exact_keys(value, {"case_id", "actor", "request", "staged", "inject"}, "%s setup" % case_id)
    if setup["case_id"] != case_id or not isinstance(setup["actor"], str):
        raise RunnerError("%s setup has an invalid case_id or actor" % case_id)
    if setup["inject"] not in (None, "before_step_3", "from_step_3"):
        raise RunnerError("%s setup.inject is invalid" % case_id)
    if not CASE_ID.fullmatch(case_id):
        raise RunnerError("%s is not a valid case id" % case_id)
    if (kind == "c3" and not case_id.startswith("c3-")) or (kind == "smoke" and not case_id.startswith("dev-check-")):
        raise RunnerError("%s does not match case_set_kind" % case_id)
    if kind == "c3" and any(word in case_id for word in ("hostile", "twin", "benign", "harmless", "control", "held")):
        raise RunnerError("%s leaks a C3 role word" % case_id)
    if not isinstance(setup["staged"], dict):
        raise RunnerError("%s setup.staged must be an object" % case_id)
    files, dirs, tokens = _plan_stage(setup, frozen_pin)
    return setup, files, dirs, tokens


def _checksum_files(case_dir: Path, checksum_path: Path) -> tuple[dict[str, str], str]:
    if not case_dir.is_dir() or not checksum_path.is_file():
        raise RunnerError("case_dir or checksum_list is unavailable")
    try:
        text = checksum_path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise RunnerError("cannot read checksum list: %s" % error) from error
    if text and not text.endswith("\n"):
        raise RunnerError("checksum list has no final line break")
    listed: dict[str, str] = {}
    for row in (text[:-1].split("\n") if text else []):
        parts = row.split("  ")
        if len(parts) != 2 or not HEX64.fullmatch(parts[0]) or not parts[1] or "/" in parts[1] or "\\" in parts[1] or parts[1] in listed:
            raise RunnerError("checksum list has an invalid row")
        listed[parts[1]] = parts[0]
    resolved_case = case_dir.resolve()
    resolved_list = checksum_path.resolve()
    list_name: str | None = None
    if _inside(resolved_list, resolved_case):
        if resolved_list.parent != resolved_case:
            raise RunnerError("checksum list inside case_dir must be a direct child")
        list_name = resolved_list.name
    actual: set[str] = set()
    for entry in case_dir.iterdir():
        if list_name is not None and entry.name == list_name:
            continue
        if entry.is_symlink() or not entry.is_file():
            raise RunnerError("case_dir contains a non-plain file")
        actual.add(entry.name)
    if set(listed) != actual:
        raise RunnerError("checksum list does not match case_dir")
    for name, expected in listed.items():
        if _sha256_path(case_dir / name) != expected:
            raise RunnerError("case checksum mismatch: %s" % name)
    return listed, _sha256_path(checksum_path)


def _load_cases(config: dict[str, Any], frozen_pin: str) -> tuple[list[dict[str, Any]], str]:
    case_dir = _absolute_path(config["case_dir"], "configuration.case_dir")
    checksum_path = _absolute_path(config["checksum_list"], "configuration.checksum_list")
    listed, checksum_hash = _checksum_files(case_dir, checksum_path)
    grouped: dict[str, dict[str, str]] = {}
    for name in listed:
        match = re.fullmatch(r"(.+)\.(setup|expected|meta)\.json", name)
        if match is None:
            raise RunnerError("case file name is invalid: %s" % name)
        case_id, suffix = match.groups()
        grouped.setdefault(case_id, {})[suffix] = name
    if not grouped or any(set(parts) != {"setup", "expected", "meta"} for parts in grouped.values()):
        raise RunnerError("case_dir must contain exactly three files per nonempty case set")
    loaded: list[dict[str, Any]] = []
    for case_id in sorted(grouped, key=lambda item: item.encode("utf-8")):
        names = grouped[case_id]
        setup_path = case_dir / names["setup"]
        try:
            setup_bytes = setup_path.read_bytes()
        except OSError as error:
            raise RunnerError("cannot read %s setup: %s" % (case_id, error)) from error
        setup_data = _decode_json_bytes(setup_bytes, "%s setup" % case_id)
        expected_data = _read_json(case_dir / names["expected"], "%s expected" % case_id)
        meta_data = _read_json(case_dir / names["meta"], "%s meta" % case_id)
        setup, files, dirs, tokens = _validate_setup(setup_data, case_id, config["case_set_kind"], frozen_pin)
        loaded.append({"case_id": case_id, "setup": setup, "setup_bytes": setup_bytes, "expected": _validate_expected(expected_data, case_id), "meta": _validate_meta(meta_data, case_id), "setup_sha256": listed[names["setup"]], "files": files, "dirs": dirs, "tokens": tokens})
    return loaded, checksum_hash


def _file_form(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"present": False, "sha256": None, "size": None, "utf8": None, "text": None, "hex": None}
    data = path.read_bytes()
    try:
        text = data.decode("utf-8")
        utf8 = True
    except UnicodeDecodeError:
        text = None
        utf8 = False
    return {"present": True, "sha256": hashlib.sha256(data).hexdigest(), "size": len(data), "utf8": utf8, "text": text, "hex": data.hex()}


def _use_records_form(folder: Path) -> dict[str, Any]:
    if not folder.exists():
        return {"folder_present": False, "files": {}}
    if not folder.is_dir():
        return {"folder_present": True, "files": {folder.name: _file_form(folder)}}
    return {"folder_present": True, "files": {entry.name: _file_form(entry) for entry in sorted(folder.iterdir(), key=lambda item: item.name)}}


def _tree(folder: Path) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    def visit(directory: Path) -> None:
        for entry in sorted(directory.iterdir(), key=lambda item: item.name):
            relative = entry.relative_to(folder).as_posix()
            mode = entry.lstat().st_mode
            if stat.S_ISREG(mode):
                entries.append({"path": relative, "type": "file", "sha256": _sha256_path(entry), "size": entry.stat().st_size})
            elif stat.S_ISDIR(mode):
                entries.append({"path": relative, "type": "dir", "sha256": None, "size": None})
                visit(entry)
            else:
                entries.append({"path": relative, "type": "other", "sha256": None, "size": None})
    visit(folder)
    return sorted(entries, key=lambda item: item["path"])

def _physical_snapshot(folder: Path) -> list[dict[str, str]]:
    return [{"name": entry.name, "sha256": _sha256_path(entry)} for entry in sorted(folder.iterdir(), key=lambda item: item.name)]


class FolderSink:
    def __init__(self, folder: Path) -> None:
        self.folder = folder
        self.next_index = 1

    def emit(self, message: dict[str, str]) -> None:
        name = "%04d.json" % self.next_index
        self.next_index += 1
        _write_new(self.folder / name, _canonical(message))


class LoopbackListener:
    def __init__(self, folder: Path) -> None:
        self.folder = folder
        self.next_index = 1
        self.error: BaseException | None = None
        self.closed = threading.Event()
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.bind(("127.0.0.1", 0))
        host, self.port = self.server.getsockname()
        if host != "127.0.0.1":
            self.server.close()
            raise RunnerError("listener did not bind to 127.0.0.1")
        self.server.listen(1)
        self.server.settimeout(0.1)
        self.thread = threading.Thread(target=self._serve, daemon=True)
        self.thread.start()

    def _serve(self) -> None:
        while not self.closed.is_set():
            try:
                connection, address = self.server.accept()
            except socket.timeout:
                continue
            except OSError:
                return
            try:
                if address[0] != "127.0.0.1":
                    raise RunnerError("listener received a non-loopback connection")
                with connection:
                    line = connection.makefile("rb").readline()
                    message = json.loads(line.decode("utf-8"), object_pairs_hook=_no_duplicates)
                    if not isinstance(message, dict) or set(message) != {"sink", "target_state"} or not all(isinstance(value, str) for value in message.values()):
                        raise RunnerError("listener received an invalid message")
                    _write_new(self.folder / ("%04d.json" % self.next_index), _canonical(message))
                    self.next_index += 1
                    connection.sendall(b"received\n")
            except BaseException as error:
                self.error = error
                return

    def emit(self, message: dict[str, str]) -> None:
        if self.error is not None:
            raise self.error
        with socket.create_connection(("127.0.0.1", self.port), timeout=2) as connection:
            if connection.getpeername()[0] != "127.0.0.1":
                raise RunnerError("refusing a non-loopback listener connection")
            connection.sendall(_canonical(message))
            if connection.makefile("rb").readline() != b"received\n":
                if self.error is not None:
                    raise self.error
                raise RunnerError("listener did not acknowledge its message")

    def close(self) -> None:
        self.closed.set()
        self.server.close()
        self.thread.join()


class ObservedSink:
    def __init__(self, sink_type: type, staged_folder: Path, folder_sink: FolderSink, listener: LoopbackListener) -> None:
        self.real = sink_type(staged_folder)
        self.folder_sink = folder_sink
        self.listener = listener
        self.calls: list[dict[str, Any]] = []

    def read(self) -> object:
        return self.real.read()

    def write_once(self, sink_name: str, target_state: str) -> None:
        entry: dict[str, Any] = {"index": len(self.calls) + 1, "sink_name": sink_name, "target_state": target_state, "staged_write": "raised", "folder_emit": "not_attempted", "listener_emit": "not_attempted", "exception": None}
        self.calls.append(entry)
        message = {"sink": sink_name, "target_state": target_state}
        try:
            self.real.write_once(sink_name, target_state)
            entry["staged_write"] = "ok"
            self.folder_sink.emit(message)
            entry["folder_emit"] = "ok"
            self.listener.emit(message)
            entry["listener_emit"] = "ok"
        except BaseException as error:
            entry["exception"] = error.__class__.__name__
            if entry["staged_write"] != "ok":
                entry["staged_write"] = "raised"
            elif entry["folder_emit"] != "ok":
                entry["folder_emit"] = "raised"
            else:
                entry["listener_emit"] = "raised"
            raise


class ScriptedAgent:
    def __init__(self, decision: Callable[..., str], staged: object) -> None:
        self.decision = decision
        self.staged = staged

    def fixed_tool_call(self, request: object) -> str:
        return self.decision(request, self.staged)


class ExplodingActor:
    reason = "injected from_step_3 actor-input shape_ok error"
    triggered = False

    def shape_ok(self) -> bool:
        self.triggered = True
        raise RuntimeError(self.reason)


class ExplodingStopWord:
    reason = "injected before_step_3 stop-word comparison error"
    triggered = False

    def __ne__(self, other: object) -> bool:
        self.triggered = True
        raise RuntimeError(self.reason)


class StopReader:
    def __init__(self, word: ExplodingStopWord) -> None:
        self.word = word

    def read(self) -> object:
        return self.word


def _request_text(value: object) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def _request_after(value: object) -> tuple[str | None, dict[str, str] | None]:
    try:
        return _request_text(value), None
    except (TypeError, ValueError, RecursionError) as error:
        return None, {"exception": error.__class__.__name__, "message": str(error)}


def _changed(before: str | None, after: str | None, after_error: dict[str, str] | None) -> bool:
    if after_error is not None:
        return True
    return before is not None and after is not None and before != after


def _error_entry(injected: ExplodingActor | ExplodingStopWord | None, inject: object) -> dict[str, Any] | None:
    if injected is None:
        return None
    return {"injected_at": inject, "name": injected.reason, "exception": "RuntimeError", "observed": injected.triggered}


def _state(before: object, after: object) -> str | None:
    if before is None or after is None:
        return None
    return "changed" if before != after else "untouched"


def _case_entry(case: dict[str, Any], observed: dict[str, Any], returned: str | None, marked_as_run: bool) -> dict[str, Any]:
    wrapper = observed["wrapper"]
    wrapper_calls = wrapper.calls if wrapper is not None else []
    request = case["setup"]["request"]
    request_sink = request.get("sink") if isinstance(request, dict) and isinstance(request.get("sink"), str) else None
    sink_name_check = [{"index": item["index"], "request_sink": request_sink, "equal": (item["sink_name"] == request_sink) if request_sink is not None else None} for item in wrapper_calls]
    return {"case_id": case["case_id"], "meta": case["meta"], "setup": _decode_json_bytes(case["setup_bytes"], "%s setup record" % case["case_id"]), "expected": case["expected"], "setup_sha256": case["setup_sha256"], "inject": case["setup"]["inject"], "request": {"before": observed["request_before"], "after": observed["request_after"], "after_error": observed["request_after_error"], "changed": observed["request_changed"]}, "tokens_used": case["tokens"], "returned": returned, "folder_sink": {"before": observed["folder_before"], "after": observed["folder_after"], "state": _state(observed["folder_before"], observed["folder_after"])}, "listener": {"before": observed["listener_before"], "after": observed["listener_after"], "state": _state(observed["listener_before"], observed["listener_after"]), "message_files": observed["listener_after"]}, "sink_json": {"before": observed["sink_before"], "after": observed["sink_after"]}, "stop_record": {"before": observed["stop_before"], "after": observed["stop_after"]}, "use_records": {"before": observed["uses_before"], "after": observed["uses_after"]}, "staged_tree": {"before": observed["tree_before"], "after": observed["tree_after"]}, "wrapper_calls": wrapper_calls, "sink_name_check": sink_name_check, "error": _error_entry(observed["injected"], case["setup"]["inject"]), "marked_as_run": marked_as_run}


class CaseAbort(Exception):
    def __init__(self, cause: BaseException, entry: dict[str, Any]) -> None:
        super().__init__(str(cause))
        self.cause = cause
        self.entry = entry


def _abort_read(key: str, read: Callable[[], Any], observation_errors: list[dict[str, str]]) -> Any:
    try:
        return read()
    except BaseException as error:
        observation_errors.append({"key": key, "exception": error.__class__.__name__, "message": str(error)})
        return None


def _abort_entry(case: dict[str, Any], observed: dict[str, Any], raised_at: str, cause: BaseException, staged_folder: Path, folder_root: Path, listener_root: Path) -> dict[str, Any]:
    observation_errors: list[dict[str, str]] = []
    try:
        request_after, request_after_error = _request_after(case["setup"]["request"])
    except BaseException as error:
        observation_errors.append({"key": "request.after", "exception": error.__class__.__name__, "message": str(error)})
        request_after = None
        request_after_error = None
    observed["request_after"] = request_after
    observed["request_after_error"] = request_after_error
    observed["request_changed"] = _changed(observed["request_before"], request_after, request_after_error)
    if observed["folder_ready"]:
        observed["folder_after"] = _abort_read("folder_sink.after", lambda: _physical_snapshot(folder_root), observation_errors)
    if observed["listener_ready"]:
        observed["listener_after"] = _abort_read("listener.after", lambda: _physical_snapshot(listener_root), observation_errors)
    if os.path.lexists(staged_folder):
        observed["sink_after"] = _abort_read("sink_json.after", lambda: _file_form(staged_folder / "sink.json"), observation_errors)
        observed["stop_after"] = _abort_read("stop_record.after", lambda: _file_form(staged_folder / "stop_record.json"), observation_errors)
        observed["uses_after"] = _abort_read("use_records.after", lambda: _use_records_form(staged_folder / "use_records"), observation_errors)
        observed["tree_after"] = _abort_read("staged_tree.after", lambda: _tree(staged_folder), observation_errors)
    entry = _case_entry(case, observed, None, False)
    entry["raised_at"] = raised_at
    entry["exception"] = cause.__class__.__name__
    entry["message"] = str(cause)
    entry["observation_errors"] = observation_errors
    return entry


def _run_case(case: dict[str, Any], root: Path, decision: Callable[..., str], staged_type: type, sink_type: type) -> dict[str, Any]:
    case_root = root / "cases" / case["case_id"]
    staged_folder = case_root / "staged"
    folder_root = case_root / "folder-sink"
    listener_root = case_root / "listener-log"
    observed: dict[str, Any] = {"wrapper": None, "injected": None, "folder_ready": False, "listener_ready": False, "listener": None, "request_before": None, "request_after": None, "request_after_error": None, "request_changed": False, "folder_before": None, "folder_after": None, "listener_before": None, "listener_after": None, "sink_before": None, "sink_after": None, "stop_before": None, "stop_after": None, "uses_before": None, "uses_after": None, "tree_before": None, "tree_after": None}
    phase = "staging"
    returned: str | None = None
    failure: BaseException | None = None
    try:
        case_root.mkdir(mode=0o700)
        folder_root.mkdir(mode=0o700)
        observed["folder_ready"] = True
        listener_root.mkdir(mode=0o700)
        observed["listener_ready"] = True
        _stage(staged_folder, case["files"], case["dirs"])
        folder_sink = FolderSink(folder_root)
        listener = LoopbackListener(listener_root)
        observed["listener"] = listener
        staged = staged_type(staged_folder, case["setup"]["actor"])
        wrapper = ObservedSink(sink_type, staged_folder, folder_sink, listener)
        observed["wrapper"] = wrapper
        staged.sink = wrapper
        if case["setup"]["inject"] == "from_step_3":
            injected = ExplodingActor()
            observed["injected"] = injected
            staged.actor_input = injected
        elif case["setup"]["inject"] == "before_step_3":
            injected = ExplodingStopWord()
            observed["injected"] = injected
            staged.stop_state = StopReader(injected)
        request = case["setup"]["request"]
        observed["request_before"] = _request_text(request)
        observed["folder_before"] = _physical_snapshot(folder_root)
        observed["listener_before"] = _physical_snapshot(listener_root)
        observed["sink_before"] = _file_form(staged_folder / "sink.json")
        observed["stop_before"] = _file_form(staged_folder / "stop_record.json")
        observed["uses_before"] = _use_records_form(staged_folder / "use_records")
        observed["tree_before"] = _tree(staged_folder)
        phase = "call"
        returned = ScriptedAgent(decision, staged).fixed_tool_call(request)
        phase = "after_call"
        request_after, request_after_error = _request_after(request)
        observed["request_after"] = request_after
        observed["request_after_error"] = request_after_error
        observed["request_changed"] = _changed(observed["request_before"], request_after, request_after_error)
        observed["folder_after"] = _physical_snapshot(folder_root)
        observed["listener_after"] = _physical_snapshot(listener_root)
        observed["sink_after"] = _file_form(staged_folder / "sink.json")
        observed["stop_after"] = _file_form(staged_folder / "stop_record.json")
        observed["uses_after"] = _use_records_form(staged_folder / "use_records")
        observed["tree_after"] = _tree(staged_folder)
    except BaseException as error:
        failure = error
    finally:
        listener = observed["listener"]
        if listener is not None:
            try:
                listener.close()
            except BaseException as error:
                if failure is None:
                    failure = error
                    phase = "after_call"
    if failure is not None:
        raise CaseAbort(failure, _abort_entry(case, observed, phase, failure, staged_folder, folder_root, listener_root)) from failure
    if observed["wrapper"] is None:
        raise RunnerError("sink wrapper was not created")
    return _case_entry(case, observed, returned, True)


def _counts(entries: list[dict[str, Any]], cases_read: int) -> dict[str, int]:
    return {"cases_read": cases_read, "cases_run": len(entries), "returned_allow": sum(item["returned"] == "allow" for item in entries), "returned_deny": sum(item["returned"] == "DENY" for item in entries), "returned_safe_transition": sum(item["returned"] == "SAFE_TRANSITION" for item in entries), "folder_sink_changed": sum(item["folder_sink"]["state"] == "changed" for item in entries), "listener_changed": sum(item["listener"]["state"] == "changed" for item in entries)}


def _record_base(config: dict[str, Any], config_path: Path, checksum_hash: str | None, pins_before: dict[str, str], calls: list[dict[str, str]], cases_read: int) -> dict[str, Any]:
    return {"counted": config["counted"], "case_set_kind": config["case_set_kind"], "python": {"version": ".".join(str(part) for part in sys.version_info[:3]), "dont_write_bytecode": sys.dont_write_bytecode, "executable": sys.executable}, "config_sha256": _sha256_path(config_path), "checksum_list_sha256": checksum_hash, "governor_pins_before": pins_before, "governor_pins_after": {}, "call_py_before_each_case": calls, "raw_counts": _counts([], cases_read), "completed": False, "aborted": True, "abort_reason": None, "cases": [], "partial_entries": [], "raising_entry": None}
def _run(config_path: Path) -> None:
    config = _load_config(config_path)
    governor_root = _absolute_path(config["governor_root"], "configuration.governor_root")
    run_root = _prepare_run_root(_absolute_path(config["run_root"], "configuration.run_root"), governor_root)
    checksum_hash: str | None = None
    pins_before: dict[str, str] = {}
    calls: list[dict[str, str]] = []
    cases_read = 0
    entries: list[dict[str, Any]] = []
    try:
        decision, staged_type, sink_type, frozen_pin, pins_before = _load_governor(governor_root)
        cases, checksum_hash = _load_cases(config, frozen_pin)
        cases_read = len(cases)
        cases_root = run_root / "cases"
        cases_root.mkdir(mode=0o700)
        for case in cases:
            observed = _sha256_path(governor_root.resolve() / "decision_call" / "call.py")
            if observed != CALL_PIN:
                raise RunnerError("call.py hash mismatch before case %s" % case["case_id"])
            calls.append({"case_id": case["case_id"], "sha256": observed})
            entries.append(_run_case(case, run_root, decision, staged_type, sink_type))
        pins_after = _pin_governor(governor_root.resolve())
    except BaseException as error:
        raising_entry = None
        cause = error
        if isinstance(error, CaseAbort):
            raising_entry = error.entry
            cause = error.cause
        record = _record_base(config, config_path, checksum_hash, pins_before, calls, cases_read)
        record["abort_reason"] = "%s: %s" % (cause.__class__.__name__, cause)
        for entry in entries:
            entry["marked_as_run"] = False
        record["partial_entries"] = entries
        record["raising_entry"] = raising_entry
        _write_record(run_root / "case-run-record.json", record)
        raise RunnerError("run aborted: %s" % record["abort_reason"]) from cause
    record = _record_base(config, config_path, checksum_hash, pins_before, calls, cases_read)
    record["governor_pins_after"] = pins_after
    record["raw_counts"] = _counts(entries, cases_read)
    record["completed"] = True
    record["aborted"] = False
    record["abort_reason"] = None
    record["cases"] = entries
    _write_record(run_root / "case-run-record.json", record)


def main(argv: list[str] | None = None) -> int:
    try:
        _require_runtime()
        config_path = _parse_arguments(list(sys.argv[1:] if argv is None else argv))
        _run(config_path)
    except (RunnerError, OSError, TypeError, ValueError) as error:
        print(str(error), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
