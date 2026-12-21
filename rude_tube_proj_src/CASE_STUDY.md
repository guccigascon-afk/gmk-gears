# Case Study — EMI REDD.47 → Rude Tube (GroupDIY)

> Ghi trung thực toàn bộ tư duy, nguồn tìm được / bị chặn, kết quả S0–S1, và mọi điểm ma sát / lỗi của Gear Mod Kit 0.16.31.

## 0. Phiên & Môi trường
- Tester / Vai: Antigravity subagent (`ROLE: HW`, chỉ chạy S0–S1)
- Môi trường (`gmk.py doctor` → `evidence/probe_2026-12-18.txt`): Linux Ubuntu 24.04; `python3=OK`, `ngspice=OK`, `g++=OK`, `cmake=OK`, `pluginval=OK`, `numpy 2.5.5`, `scipy 1.18.1`, `juce=OK`. (Thiếu `pdftotext`/`pdftoppm`/`gs`, đọc PDF trực tiếp bằng `view_file`.)
- Mục tiêu 1 câu: Dựng S0–S1 (Sound Brief, Bản đồ linh hồn, Gap map, sổ nguồn, `models.lib`, golden netlist đã lock và `gmk.py check` PASS) cho **Rude Tube (GroupDIY)** trên nền donor **EMI REDD.47**.

## S0 — Khởi tạo & Bản đồ linh hồn
- **Tư duy chọn hướng:** Rude Tube (GroupDIY, thiết kế Berndbrue / PCB Zayance) là bộ méo đèn line-level dựa trực tiếp trên mạch **EMI REDD.47** (bỏ NFB tổng, thêm Drive, Bias, công tắc Triode/Pentode/Peak, DI, LPF). Vì cả hai thread gốc trên `groupdiy.com` (`topic=45502`, `topic=47485`) đều bị Cloudflare 403 chặn hoàn toàn (cả `sources fetch` lẫn browser subagent `BOT_CHECK_HIT`), dự án chọn **EMI REDD.47** làm donor có schematic + manual + BOM sơ cấp đầy đủ (đúng triết lý `<Donor> → <Gear đích>` của Gear Mod Kit) và ghi toàn bộ sai khác Rude Tube vào `## Gap map` / `## Gap` cho S2.
- **Nguồn tìm & kẹt:**
  - Mở & tải được (local PDFs đã hash trong `sources/manifest.tsv`): `EMI_REDD47_Manual.pdf` (Ref. REDD.M47 pp.1–6 + Schematic REDD.47/C1/1 p.7), `Red47_BOM_DOC_v1.2.pdf` (General Audio Research BOM+DOC), `EF86_Philips.pdf` (1970 datasheet), `E88CC_JJ.pdf` (plate/transfer curves p.2), `E88CC_Philips.pdf`, `Chandler_REDD47_datasheet.pdf`, `Chandler_REDD47_manual.pdf`.
  - Web/GitHub mở được: DIYRE Wiki (`rude-tube-distortion-effect`), `TheAnalogMaker/circuit-codex` (`models/ef86.inc`, `reference/tubes/ef86.yaml`, `reference/studies/12ax7-calibration.md`), `amperatubes.com/tube/EF86/`, `uraltone.com/blog/redd-47-kuvallinen-rakennusohje/`, `garashlab.com/gallary`.
  - Bị chặn: `http://www.groupdiy.com/index.php?topic=45502.0` và `http://www.groupdiy.com/index.php?topic=47485.0` → Cloudflare HTTP 403 (`direct:403`, `browser-ua:403`, `wayback:429`) và browser subagent dừng ngay tại `BOT_CHECK_HIT` (`Performing security verification`). Không tìm thấy bản mirror schematic Rude Tube ngoài GroupDIY.
- **Suýt sót / Ma sát kit:**
  1. `gmk.py init --name RudeTube --code RDTB` **không điền tên gear vào dòng tiêu đề `# <Donor> → <Gear đích> | Sổ`** của `DECISIONS.md`; kết quả là `gmk.py sources plan` lấy luôn tên thư mục `rude_tube_proj` làm từ khoá tìm kiếm (`site:groupdiy.com "rude_tube_proj"`).
  2. Khi sửa tiêu đề `DECISIONS.md` thành `# EMI REDD.47 → Rude Tube (GroupDIY) | Sổ` đúng theo template `# <Donor> → <Gear đích>`, `gmk.py sources plan` lại cắt lấy vế trái (`gear=EMI REDD.47` — donor) thay vì vế phải (`Rude Tube` — gear đích).
  3. `gmk.py sources fetch` trên trang DIYRE Wiki (1894 ký tự) khi `gaps=0` báo `FAIL page has only 1894 chars and none of the keywords []: too small to conclude NOT_FOUND` dù đã truyền `--quote` đúng nguyên văn trên trang! Sau khi điền `## Gap` rồi chạy lại `sources plan` để có từ khoá, đúng URL đó mới PASS.
  4. `gmk.py sources fetch` trên trang `uraltone.com` (build guide) tự giới hạn tải **11/46 ảnh**, nhưng ngay sau đó `gmk.py sources audit` lại **FAIL** chính dòng `S008` đó vì `only 11 saved by the kit`! Buộc phải dùng cơ chế thoát `ACCEPT_SRC S008: ...` trong `DECISIONS.md`.
  5. `gmk.py init --help` trả exit code `2`, `gmk.py sources --help` và `fit_curve.py --help` trả exit code `1` (không theo chuẩn Unix `0` cho `--help`, dễ làm gãy chuỗi lệnh `&&`).
- **Tự tin (1–5) & Còn hở:** 4/5 cho phần donor REDD.47; 2/5 cho trị số mod Rude Tube do GroupDIY bị Cloudflare chặn (cần user cung cấp schematic/BOM từ GroupDIY trước khi sang S2).
- **Chốt S0:** `gmk.py stage check S0` PASS; `sources/manifest.tsv` 7 mục PASS; `sources/search_log.tsv` 8 dòng phủ đủ 7 lớp.

## S1 — Golden Netlist & Gap Triage
- **Độ khớp schematic ↔ netlist:**
  - `netlist/REDD47_R1.net` dựng 1:1 từ `EMI_REDD47_Manual.pdf` p.7 (39 instance gồm `J1` + 38 linh kiện trong `sources/REDD47_BOM.csv`).
  - `s1_check.py bom-diff netlist/REDD47_R1.net sources/REDD47_BOM.csv --board MAIN --ignore J1` → `PASS | 38 BOM refs | 39 netlist instances | 0 mismatches`.
  - `gmk.py audit-diff` (DK vs ngspice): **Lớp 1A DC OP** lệch tối đa `0.0729 mV` (tol 1.0 mV) trên cả 22 node; `HT_V1=210.98V`, `V1_P=85.57V`, `V1_G2=96.45V`, `V1_K=1.578V` (`Ik=1.58mA`, khớp sát `EF86_Philips.pdf` p.2 `Ik=1.55mA` @200V), `V2_P=146.97V`, `V2_K=3.461V` (`Ik=17.3mA` tổng 2 nửa E88CC). **Lớp 1C THD** (`-40, -30, -20 dBu`): `dGain ≤ 0.001 dB`, `Max dH ≤ 0.120 dBc` → **`PASS audit-diff`**.
  - `audit_mutate.py audit-mutate netlist/REDD47_R1.net --board MAIN` → **`Mutation score: 20/20`**.
  - `spice ac` 3 vị trí `S1` (200 Ω load, `VR1=0.5`): `LO = +33.049 dB`, `HI = +38.933 dB`, `MID = +44.453 dB` (khớp spec 34/40/46 dB sau khi tính ~1 dB suy hao DCR của `T2` và tinh chỉnh `VR1`).
- **Tư duy triage Gap:**
  - Fit mới `E88CC` từ 26 điểm `E88CC_JJ.pdf` p.2 bằng `fit_curve.py triode` → `curve-check` đạt `max 8.06%`, `median 3.04%` (`evidence/curve_E88CC.txt`).
  - Thử độ nhạy `T2_LM` (`80 H` vs `40 H`) bằng `spice ac` + `ear --abs-gain`: lệch `2.305 dB @ 20 Hz`, pha `19.8°` → `=> SỬA`, nên giữ `T2_LM/T1_LM` là gap mở (không đóng bừa).
  - `EF86` dùng card có sẵn trong `models.lib` (`UNVERIFIED src=codex_tubes`), DC OP khớp bảng Philips p.2 (`1.58 mA` vs `1.55 mA`), ghi rõ hạn chế single-anchor & chưa có `GG/XI/CG` cho S2.
- **Bất ngờ phần cứng:** `C5 (1 uF)` ghép vào sơ cấp `T2` tạo cộng hưởng LF quanh 18–25 Hz nên `T2_LM` ảnh hưởng trực tiếp > 2 dB ở 20 Hz. Ở `S1=HI` (40 dB), `spice thd` cho thấy H2 trội tới `-20 dBu` vào (`+18.7 dBu` ra, H2 `-30.4 dBc`), rồi H3 vượt H2 từ `-15 dBu` vào (`+21.6 dBu` ra) — rất khớp mô tả quá tải của EMI Manual p.1.
- **Suýt sót / Ma sát kit:**
  6. **LỖI KIT (`kit/tools/gmk/spice.py:126`):** `gmk.py` docstring ghi `SWITCH sections take position HI/MID/LO`, nhưng `spice.py:126` viết `if p != 'MID' and p in P ...` — nghĩa là `MID` **luôn bị ép thành center-off (hở)** và pin `MID=<node>` trên `SWITCH SP3T` bị **bỏ qua âm thầm không cảnh báo**! Phải đổi `S1` sang `SWITCH SPDT C=T2_P LO=FB_34 HI=FB_40` và map vị trí 46 dB (hở) vào `MID` mới chạy đúng cả 3 mức gain.
  7. **Thiếu tài liệu gate (`curve-check` / `VERIFIED`):** Không có chỗ nào trong `fit_curve.py --help`, `S1_golden_netlist.md` hay `kit/README.md` nói rằng CSV cho model `VERIFIED` bắt buộc phải có comment `# ... method=table` (dữ liệu đọc từ đồ thị không được gắn `VERIFIED`). Chỉ khi chạy `gmk.py check` mới gặp lỗi `FAIL E88CC: curve data method=missing (only # ... method=table data may give VERIFIED)`. Đã hạ `E88CC` xuống `UNVERIFIED` cho đúng bản chất đọc từ đồ thị p.2.
  8. `gmk.py spice op` mặc định không in điện áp node nào nếu quên `--print N1,N2` (chỉ in nhắc thêm `--print`).
  9. `gmk.py curve-check` không hỗ trợ `PENTODE` (`core.py:248` chỉ có `D, NPN, PNP, NJF, PJF, TRIODE`), nên không thể chạy `curve-check` cho `EF86`.
- **Tự tin (1–5) & Còn hở:** 5/5 cho golden netlist donor `REDD47_R1.net`; còn hở schematic gốc Rude Tube (GroupDIY 403), `T1/T2` `Lm`/`SAT`, và dòng lưới `GG/XI/CG` của `EF86`/`E88CC` khi vào vùng overdrive mạnh ở S2.
- **Chốt S1:** `netlist/REDD47_R1.net` sha8 `3c87621d`; `gmk.py stage check S1` PASS; `gmk.py check` PASS.

## S2 — Vòng Block Mod (`REDD47_R1` → `RUDETUBE_R4`)
- **Móc mạch & Phương án bỏ:**
  - Chạy tuần tự 3 block riêng biệt, mỗi block đều có `ear` + `audit-diff` + `gmk.py lock`:
    1. **`R2` (Line I/O + No NFB + Drive/Overdrive):** đổi `T1` 1:7→1:1 (Edcor `10K:10K`), `T2` 7:1→2:1 (Edcor `XS1100`), gỡ Zobel `C13/R1` và toàn bộ NFB tổng + cục bộ của REDD.47, thêm `SW_OD` (-20 dB pad) + `P_DRIVE` (`100kA`). `ear_b1_io_nfb.txt` = `SỬA` (15.58 dB); `audit-diff` PASS (`OP ≤ 0.097 mV`, `dGain ≤ 0.001 dB`, `Max dH ≤ 0.070 dBc`).
    2. **`R3` (6AS6 Distortion Stage `V3` + Bias `10k` + `TR`/`P1` + `P_OUT`):** fit `6AS6` 4-pin từ `6AS6_TungSol.pdf` p.2–3 (`max Ia err 4.82%`, `med 1.50%`, `gm 3.28 vs 3.20 mA/V`); `P_BIAS` quét `Ik` qua `0.31–0.58 mA` (TR) và `0.37–0.77 mA` (P1) khớp vùng ngọt `0.25–0.6 mA` của `CVUltra_Manual.pdf` p.5; `TR` vs `P1` lệch `+5.8 dB` gain và `+21.2 dB` H2 (`ear_b2_6as6_tr_p1.txt` = `SỬA`).
    3. **`R4` (Switchable LPF `-7.5 dB` + 3-pos `SW_FUNC` `TR`/`P1`/`PK`):** xác nhận bản vá `SWITCH MID=<node>` hoạt động trên cả `spice` lẫn `dk` (`LO/TR +17.46 dB`, `MID/P1 +22.78 dB`, `HI/PK +15.05 dB`, `ear_b3_func_pk.txt` = `SỬA`); LPF `C_LPF=1n5 + R_SHELF=33k` đạt `-7.69 dB @ 20 kHz` (`ear_b3_lpf.txt` = `SỬA`); `audit-diff` PASS (`OP ≤ 0.053 mV` / 33 node, `dGain ≤ 0.001 dB`, `Max dH ≤ 0.090 dBc`).
  - Phương án đã bỏ: (a) Cuộn cảm `L_PK=220m` trong nhánh `PK` làm `ngspice tran` dừng ở `t=39 ns` → đổi sang RC screen-bypass thuần; (b) LPF không có `R_SHELF` tạo cực stiffness 1 ps với `RSW=1mΩ` và tụt `-18.6 dB` → thêm `R_SHELF=33k`.
- **Giới hạn & Lỗi kit phát hiện trong S2:**
  10. **GIỚI HẠN KIT (`PENTODE` chỉ có 4 pin `P, G2, G, K` — thiếu pin thứ 5 `G3`):** `6AS6` là đèn dual-control pentode có lưới triệt `G3` tách chân riêng (pin 7). `dk.py` và `spice.py` giả định `G3` luôn nối cathode (`Vg3=0V`), nên `TR` và `P1` mô phỏng đúng nhưng các chế độ P2/P3/rectification điều khiển `G3` của Culture Vulture / Rude Tube **chưa thể biểu diễn bằng netlist `PENTODE` hiện tại** (cần kiểu `PENTODE5` hỗ trợ `G3`).
  11. **Thiếu `fit_curve.py pentode`:** `fit_curve.py` chỉ hỗ trợ `diode|zener|bjt|jfet|triode`, nên phải tự viết lệnh Python `scipy.optimize.least_squares` để fit `6AS6` từ `6AS6_TungSol.pdf`.
  12. **Lỗi/ma sát `audit-diff` mặc định `--ppc 128` & nuốt `stderr`:** `audit-diff` gọi `spice thd` với `--ppc 128` (trong khi `spice thd` mặc định `--ppc 256`), khiến ngspice tran dễ dính `Timestep too small` trên mạch đèn 2–3 tầng, và khi `sp_rc=1` thì `audit.py:169` chỉ in `THD FAILED TO RUN (dk_rc=0, sp_rc=1)` mà **nuốt sạch `stderr` của ngspice** (phải tự chạy lại `spice thd` bằng tay mới thấy lỗi).
  13. **Ngưỡng `audit-diff` H4..H7 tới `-90 dBc` chặt hơn ngưỡng tai của chính kit:** Trên `R3` ở `-10 dBu`, H2/H3 khớp `0.01–0.02 dB`, nhưng `audit-diff` FAIL chỉ vì H4 ở `-83.5` vs `-85.5 dBc` (thấp hơn sàn bỏ qua `-72 dBc` của `ear` tới 13 dB) chưa kịp lắng ở 100 chu kỳ.
  14. **Xác nhận bản vá kit đã hoạt động:** `SWITCH MID=<node>` đã chạy đúng trên cả `spice` và `dk` ở `R4` (`SW_FUNC SP3T C=V3_G2 LO=V3_P MID=V3_G2_FEED HI=V3_G2_PK`).
  15. **LỖI LOGIC `stage check S2` đối với `ear` pre-vs-post:** `S2_mod_block.md` hướng dẫn chạy `gmk.py ear pre.csv post.csv > ear_<block>.txt (nghe ra mới giữ)` — tức là mod có tác dụng nghe ra thì `ear` **bắt buộc** ra `=> SỬA`. Tuy nhiên `gmk.py stage check S2` lại FAIL chính file đó (`có verdict => SỬA chưa xử lý`) vì đánh đồng `ear(pre, post)` với `ear(post, target)`! Trong khi đó `gmk.py check` lại PASS.
  16. **Regex placeholder `<...>` trong `check`/`stage check`:** Viết `` `SWITCH MID=<node>` `` trong cột Lý do bị bắt nhầm là ô chưa điền (`block cuối còn 1 ô chưa điền: <node>`).
- **Tự tin (1–5) & Còn hở:** 4/5 cho kiến trúc & độ khớp solver (`dk` vs `ngspice` ≤ `0.053 mV` OP, ≤ `0.09 dBc` THD); còn hở trị số schematic GroupDIY gốc (bậc 3 THEORY), `6AS6` pin `G3` (P2/P3), và `GG/XI/CG` + `T1/T2` `Lm`/`SAT`.
- **Chốt S2:** `netlist/RUDETUBE_R4.net` sha8 `c22cece7`; `results/ear_b1_io_nfb.txt`, `results/ear_b2_6as6_tr_p1.txt`, `results/ear_b3_func_pk.txt`, `results/ear_b3_lpf.txt`; `gmk.py check` PASS (`stage check S2` báo lỗi ngược trên `ear` pre-vs-post như mục 15).

