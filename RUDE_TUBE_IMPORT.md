# rude_tube: trạng thái nhập 21/12 (kiểm bằng `gmk.py check --root`, không --release)
- `rude_tube_proj_src`: PASS kèm 1 ACCEPT chưa duyệt.
- (5 bản dưới đây nay nằm ở `rude_tube_variants/`) `cut`, `n7`, `rc`: FAIL (2), 1 ACCEPT chưa duyệt; `evidence/curve_EF86.txt`, `curve_6AS6.txt` bị gate đánh.
- `n2`, `p1`: FAIL (6): thiếu `rude_tube_45502_full.md` ở gốc project, `sources/ev/S005.txt` (OPENED nhưng rỗng/thiếu), 1 claim chưa có probe.
Chưa sửa gì: đây là bản chụp để người/agent tiếp quản chọn bản chuẩn.

## rude_tube_raw/ (nhập 21/12 từ Rude_Tube_RAW_FINAL_WITH_DATASHEETS.zip, nguyên bản byte-exact)
Dữ liệu thô, không phải Project gmk: 01 Original EF86/6AS6/ECC88 (sơ đồ, BOM, thread log 45502/49623, mod refs), 02 IVORY 6N2P/12AX7 (BOM, tonestack), 03 datasheet linh kiện (EF86 Mullard, 6AS6, 6N23P, E88CC, Cinemag, TL783...).
`rude_tube_45502_full.md` có ở `rude_tube_raw/01_*/03_thread_logs/`; n2/p1 đang thiếu file này ở gốc project.
Chưa đưa curve EF86 thật vào kit (K1b vẫn dùng fixture SYNTHETIC): datasheet PDF có đường cong, chưa số hóa.

## Runtime DK trong rude_tube (21/12)
`rude_tube_proj_{src,n2,n7,p1,rc}/dsp/source/gmk_dk_runtime.h` = 895b639d (kit 8892c75); kit hiện tại = ceb723af (809c2f2). Khác duy nhất: `make_shared<TblCacheEntry>()` -> `shared_ptr(new TblCacheEntry())` (4 chỗ, không đổi toán). `cut` đã là ceb723af.
Không đồng bộ khi nhập vì evidence (audit4b, verify_cpp, cpu, CHECK_RESULTS) đóng dấu runtime.h=895b639d. Thử đồng bộ trên bản sao: `gmk check` (không --release) giữ nguyên kết quả. Ai đồng bộ thì phải chạy lại verify-cpp/audit-4b để đóng dấu mới.
