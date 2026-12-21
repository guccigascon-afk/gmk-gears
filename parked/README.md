# parked/ — gear projects restored from kit history (21/12), no active work

Byte-exact from `guccigascon-afk/VSTRIPX_FINAL_ALL` history (every blob hash checked against `git ls-tree`).

| dir | from kit commit | why parked | gate (kit ace7679, `gmk.py check --root <dir>`, no --release) |
|---|---|---|---|
| `ab528_gate/` | 0dd650a (parent of 30b4bf6 which removed it) | AB528 deferred by Thang 18/12; not released: anchor 3/16 FAIL, 4 PROXY cards, CPU > 25 % | rc=0 `=> PASS` (evidence lines still print FAIL: anchor_main 3, audit_diff g4 3 rows, g4_kit0.16.27 1 row) |
| `vstripx/` | 24cc523 (last tree before cleanup d6085a1, 11/12) | V-STRIP X r2–r5 work dir, pc_mirror, packaged zips; superseded by `vstripx_src/` | not a gmk Project (no DECISIONS.md); not run |

Not restored (still in a repo or not a gear project): `donors/` (still on kit `main` d6085a1: TGL_Levels_1.3.3.zip, VDLMU524_Hardware_1_2_1_Source.zip); `gmk/` (kit release zips 0.15.3/0.16.1, not a gear).
