# gmk-gears

> Agent mới: kế hoạch và thứ tự việc nằm ở repo kit, `gearmodkit/docs/NEXT_AGENT_PROMPT.md`. Trạng thái từng gear: `HANDOFF.md`. Repo này đang public.

Các project gear của Gear Mod Kit (kit nằm ở repo public `guccigascon-afk/VSTRIPX_FINAL_ALL`, nhánh `feat/v1-kit-and-vstripx`). Repo này giữ dữ liệu từng gear (netlist, nguồn, bằng chứng, DSP sinh ra); kit giữ công cụ + luật.

| Thư mục | Là gì |
|---|---|
| `mp573_gate/` | MP573, mạch thử khó nhất (chuyển từ repo kit 21/12) |
| `vstripx_src/` | V-STRIP X (chuyển từ repo kit 21/12; không sửa khi chưa hỏi) |
| `VDLTS500_0_1_6/` | VDLTS500 0.1.6 (chuyển từ repo kit; `check --release` rc=0 PASS; chưa kéo max/chưa đóng băng theo Thang; Windows VST3 CI đã chuyển sang đây) |
| `rude_tube_proj_src/` | rude_tube (bản đầy đủ: có `rude_tube_45502_full.md`) |
| `rude_tube_variants/rude_tube_proj_{cut,n2,n7,p1,rc}/` | các bản làm việc 20-21/12 của rude_tube, giữ nguyên nội dung để so (khác `src` 4-19 file). Không bản nào qua `gmk check` (xem `RUDE_TUBE_IMPORT.md`) |
| `parked/` | gear hoãn và bản V-STRIP X cũ, xem `parked/README.md` |
| `docs/evidence_2026-12-23/` | nghiên cứu, số đo, bài thi MP566 lần 1; mục lục `INDEX.tsv` |
| `rude_tube_raw/` | dữ liệu thô: sơ đồ, BOM, thread log, datasheet (không phải Project gmk) |
| `tools/check_layout.py` | kiểm bố cục repo (rác, bản biến thể lạc chỗ, thư mục thiếu); chạy trong CI |

Bố cục để đường dẫn tương đối chạy: kit nằm cạnh các thư mục gear, dưới tên `gearmodkit/`. CI repo này tự checkout kit về đúng chỗ đó. Chạy tay:

```
git clone https://github.com/guccigascon-afk/VSTRIPX_FINAL_ALL kit && git -C kit checkout 8ca88f989e7356171f81c553b9fdd04810b005ea   # = KIT_REF trong .github/workflows/ci.yml
mv kit/gearmodkit gearmodkit
python3 -I gearmodkit/kit/tools/gmk.py check --root mp573_gate --release --allow-accept
```

Lịch sử git của `mp573_gate/`, `vstripx_src/` trước 21/12 nằm ở repo kit.
