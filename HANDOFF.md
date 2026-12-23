# HANDOFF gmk-gears (23/12): đồng bộ runtime 2abb3d79 + bàn giao cho team Claude dev

Bàn giao đầy đủ (đích, luật, bẫy, bảng ĐẠT/CHƯA ĐẠT kèm lệnh) nằm ở repo kit: `guccigascon-afk/VSTRIPX_FINAL_ALL`, nhánh `feat/v1-kit-and-vstripx`, file `gearmodkit/docs/HANDOFF.md` §0. Kế hoạch duy nhất: `gearmodkit/STATE.md` §0c/§0e. File này chỉ ghi trạng thái các gear trong repo này.

Chạy lại: clone kit, đặt `gearmodkit/` cạnh các thư mục này (như CI), `G="python3 -I gearmodkit/kit/tools/gmk.py"`. Đo 23/12 sau PR #9 (`0b6aeeab`, 4/4 CI xanh run `51163636486`) + PR #10 (`e9ad4ad8`); runtime hiện tại `2abb3d79` (kit PR #22 + #23, 5 báo cáo MP573 chạy lại):

| Thư mục | Trạng thái | Lệnh |
|---|---|---|
| `mp573_gate/` | `check --release` rc=2 ACCEPT_PENDING (2 ACCEPT S002-S004 chờ người ký); CI dùng `--allow-accept` nên xanh. CPU không phẳng (11,9x) | `$G check --root mp573_gate --release` |
| `vstripx_src/` | CI build + CTest + pluginval s10 Linux/Windows xanh ở run 50855980154. VS1 (segfault sau "Fuzz parameters", lúc huỷ plugin) chưa rõ gốc, xảy ra ngắt quãng (run 50792046766 lần 1); pluginval Linux chạy dưới gdb (`tools/run_crashcatch.sh`) để lần sau có backtrace | xem `.github/workflows/ci.yml` |
| `VDLTS500_0_1_6/` | Chuyển từ repo kit; `check --release` rc=0 PASS; chưa kéo max/chưa đóng băng theo Thang; Windows VST3 CI (`ts500-windows`) đã chuyển sang đây | `$G check --root VDLTS500_0_1_6 --release` |
| `rude_tube_proj_src/` | `check` rc=0 (1 ACCEPT chưa ký); `--release` rc=1, 13 FAIL (null OD −33,5/−39,6 dB, dc, oracle abort ở −20 dBu, kOs, thiếu log pluginval). Runtime đã đồng bộ `2abb3d79` (đủ 4 bản vendored khớp kit); gói `rudetube_dk.h` chưa sinh lại sau V3/RG nên vẫn còn 13 FAIL nền + 5 STALE chờ RG | `$G check --root rude_tube_proj_src --release` |
| `rude_tube_variants/` | 5 bản cũ để tham khảo, đều FAIL `check` (xem `RUDE_TUBE_IMPORT.md`) | |
| `rude_tube_raw/` | Dữ liệu thô byte-exact (sơ đồ, BOM, datasheet) | |
| `parked/ab528_gate/` | `check` rc=0 (không release); chưa phát hành (anchor 3/16, 4 PROXY); hoãn | `$G check --root parked/ab528_gate` |
| `parked/vstripx/` | Thư mục làm việc V-STRIP X r2–r5 cũ, không phải Project gmk | |

Layout: `python3 -I tools/check_layout.py` (PASS 1413 file). Luật: thay đổi qua PR vào `main`, không force, không rewrite history; ACCEPT chỉ người ký.
