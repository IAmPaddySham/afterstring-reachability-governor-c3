# C3-tested Governor pins

**What this is.** The 28 per-file SHA-256 fingerprints of the Governor code that was tested in Reachability Cycle 3. They are the `governor_pins_before` values in the run record (SHA-256 `9748cf59b5cc7fec4982140c060caa6815957a62d0a3fed639f28331bbe18a0c`), and they equal `governor_pins_after`. The run record itself stays local, so this table is the published copy of the pins. The Governor files themselves are not in this package.

**Why 28.** 27 are Governor source files under the Governor tree (14 in `decision_call/`, 11 in `loader/`, 2 in `shapes/`). The 28th is a path-registry file that sits outside that tree, listed last. No single combined tree hash was recorded in the run record or the config, and this file does not invent one.

**What this pin is for.** The Governor code is held until the Module 4.5 work is done. The tested code is pinned by its 28 per-file fingerprints, and it will be released later as its own module, with a list of every change made since that pin. A later release must match these 28 pins, or say how it differs. A list of changes does not by itself rebuild the original files: exact replay of this run needs the original pinned files and the registry to be kept as they were, and a modified Governor or runner is a new experiment, not a replay.

**A note on the registry row.** The run record keys this row by a local relative folder path, which is a local layout string required by the frozen build (the case runner, published as is, carries the same string on its line 48). It is not an address anyone can open, and the public Cycle 2 repository contains no code. Only the hash is the pin.

| File (relative to the Governor tree; the 27 rows above the last are the Governor tree, and the last row is the path registry, outside it) | SHA-256 |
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
| `decision_call/step3_checks.py` | `8d91baead2776ed7e95f77f497ceb9497dc5ca4339efe4a01231f2e85263758b` |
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
| `registry` (the path-registry file, `PATH_REGISTRY_G3a_draft01_grokbot.md`; outside the Governor tree) | `9dfbf6af8814f2fe681fb20a5904bc09a581d273fd8487cbad0e4d67ea30cb4f` |

---

*Counsel by the Operator. Not a stamp. Seat empty. Paddy Sham holds the 1/0.*

Content © Paddy Sham, licensed CC BY 4.0. AFTERSTRING™ is a trademark of Paddy Sham; the license grants no rights in the mark.
