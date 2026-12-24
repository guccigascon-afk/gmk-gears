# HANDOFF gmk-gears: trạng thái các gear (đo lại 24/12/2026)

> **Kế hoạch không nằm ở repo này.** Đích, luật, thứ tự việc: repo kit `guccigascon-afk/VSTRIPX_FINAL_ALL`, nhánh `feat/v1-kit-and-vstripx`, file `gearmodkit/docs/NEXT_AGENT_PROMPT.md`.
> **Mọi gear ở đây đang đóng băng** cho tới khi bài thi MP566 đạt (`NEXT_AGENT_PROMPT.md` §1, §4). Đừng sửa lẻ trên gear.

Chạy lại: clone kit, đặt `gearmodkit/` cạnh các thư mục này (như CI), `G="python3 -I gearmodkit/kit/tools/gmk.py"`. Bảng dưới đo 24/12 trên `main` (`5985d4f`) với kit `178aaed`; `2507e25` cho cùng kết quả ở TS500, MP573, `rude_tube`. Runtime cả 4 bản sống: `471d7de0`, khớp kit.

| Thư mục | Trạng thái | Lệnh |
|---|---|---|
| `VDLTS500_0_1_6/` | `--release` rc=0 PASS. PASS nghĩa là đủ bằng chứng, không phải hết cỡ | `$G check --root VDLTS500_0_1_6 --release` |
| `mp573_gate/` | `--release` rc=2 ACCEPT_PENDING (2 ACCEPT); thêm `--allow-accept` như CI thì rc=0. Thang đã đồng ý S002–S004 ngày 23/12, chưa có file `--approvals` | `$G check --root mp573_gate --release` |
| `rude_tube_proj_src/` | `check` rc=0 (1 ACCEPT chưa ký); `--release` rc=1, 161 dòng FAIL, trong đó 138 dòng cùng một gốc: `evidence/verify_cpp_r7_spice.txt` chạy thiếu `--outdir` (69 lần chạy, mỗi lần 2 dòng) | `$G check --root rude_tube_proj_src --release` |
| `vstripx_src/` | Không phải Project gmk. CI build + pluginval s10 Linux/Windows xanh ở run 51462715993. VS1 (segfault ngắt quãng sau "Fuzz parameters") chưa rõ gốc; pluginval Linux chạy dưới gdb (`tools/run_crashcatch.sh`) để lần sau có backtrace | `.github/workflows/ci.yml` |
| `parked/ab528_gate/` | `check` rc=0 (không release); hoãn từ 18/12 | `$G check --root parked/ab528_gate` |
| `parked/vstripx/` | Thư mục làm việc V-STRIP X r2–r5 cũ, không phải Project gmk | |
| `rude_tube_variants/` | 5 bản làm việc 20–21/12, chỉ để so, đều FAIL `check` (`RUDE_TUBE_IMPORT.md`) | |
| `rude_tube_raw/` | Dữ liệu thô nguyên bản (sơ đồ, BOM, datasheet) | |

Nghiên cứu, bài thi MP566 lần 1, số đo: `docs/evidence_2026-12-23/`, mục lục ở `INDEX.tsv`.

Bố cục: `python3 -I tools/check_layout.py`. Luật: thay đổi qua PR vào `main`, không force, không rewrite history; ACCEPT chỉ người ký.
