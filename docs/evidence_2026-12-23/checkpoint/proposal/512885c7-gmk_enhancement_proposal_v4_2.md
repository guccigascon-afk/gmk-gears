# Gear Mod Kit (GMK) — Đề Xuất Nâng Cấp Vòng 4 (V4)

**Ngày chốt dữ liệu:** 2026-12-24

**Phạm vi:** Nghiên cứu & đề xuất (Proposal-Only, không sửa repo live)

**Đối chiếu trực tiếp:** `guccigascon-afk/VSTRIPX_FINAL_ALL` (`feat/v1-kit-and-vstripx`, `gearmodkit/docs/NEXT_AGENT_PROMPT.md`) và `guccigascon-afk/gmk-gears` (PR #15: `coverage.tsv`, `proposal_items.tsv`, `blocksize_verdict.txt`, `hph_validate.txt`, `ef86_joint.txt`).

## 0. Tóm Tắt Điều Hành & Quy Tắc Giấy Phép Hiện Hành

### Ràng buộc giấy phép thực tế (Đã chốt ở PR #15)

Hai repo vẫn giữ **PUBLIC** (để không đụng trần phút GitHub Actions) và CI của `gmk-gears` phát hành file `.vst3` tải công khai (`TS500`, `V-STRIP X`). Vì hành vi phân phối đang diễn ra:

1. **Code C++ chạy trong kit / nhúng vào `.vst3`:** Bắt buộc giấy phép thoáng (`MIT`, `BSD`, `Apache-2.0`, `ISC`, `CC0`, `Unlicense`).

2. **Tool chạy ngoài (CLI, CI, Python, MCP server, script đo):** Dùng được cả `GPL` / `LGPL` / `AGPL` theo chế độ **run-only / import-only** (tuyệt đối không copy code vào `.vst3`).

3. **Datasheet hãng & bài báo học thuật (PDF):** Chỉ trích tham số/đồ thị để tham khảo và số hóa; không đóng gói PDF có bản quyền vào repo public.

4. **Kỷ luật bằng chứng:** Mọi số liệu, giấy phép và URL bên dưới đều được đối chiếu từ nguồn gốc mở trực tiếp; bất kỳ chi tiết nào chưa mở được nguồn gốc đều gắn nhãn **`ĐOÁN`**. Không lặp lại bất kỳ tool nào đã bị Claude bác hoặc đã đóng trong `coverage.tsv` PR #15 (`SymPy`, `lmfit`, `Eigen`, `Fastor`, `KFR`, `vdt`, `cmajor`, `ceres-solver`, `nlopt`, `osqp`, `soxr`, `r8brain`, `choc`, `Signalsmith`, `pffft`, `FFTConvolver`, `simdjson`, `Boost.Multiprecision`, `jafit`, `JAmodel_Python`, `pyjam`, `OpenMagnetics/MKF`, `AnalogTapeModel`, `chowdsp_utils`, `lcapy`, `pyloudnorm`, `auraloss`, `docling`/`marker`/`MinerU`/`pymupdf4llm`, `KiCAD-MCP`, `BOMDiff`, `Electrona_uTracer`, `AFL++`, `bloaty`, `clap-validator`, `pamplejuce`).

### 5 Đòn Bẩy Giá Trị Cao Nhất Của Vòng 4 (Ưu tiên làm ngay)

1. **Chốt `V-STRIP X` treo hồi phục sau `+24 dBFS` (`hph_validate.txt`, lệch `57.87 dB`):** Phân tách dứt điểm lỗi blocking distortion thật (`τ = R_g·C_c`) hay Newton trượt miền hội tụ; áp dụng **Capped-Step / New-Iterate Newton** (Holmes & van Walstijn DAFx-15) để giữ số vòng lặp phẳng qua `1×–8× fs` mà không làm sai nghiệm ở `-12 dBFS`.

2. **Hạ áp suất alias `rude_tube` `P1_OD2` (đang vượt ngưỡng `31 dB` ở 8× OS) đúng hướng, né bẫy:** Không đốt thời gian thử AA-IIR + compensation trên bilinear (đã chứng minh làm **tăng** alias toàn dải trong DAFx20in22) hay cubic AA-IIR cho mạch có trạng thái (DAFx24 bác bỏ). Tập trung vào ADAA bậc 1–2 tính ở **`float64`** (`prevX`/`prevF`) + `jatinchowdhury18/ADAA` (BSD-3) cho tầng tĩnh, và **PolyADAA** (DAFx26, `+27.08 dB` ΔSNR) kết hợp `2× OS` nếu tách được tầng memoryless.

3. **Khởi tạo biến áp 5 tham số không cần máy đo vật lý:** Xác nhận rạch ròi 4 nhóm tham số suy được từ datasheet (`DCR`, `n1/n2`, `L_leak`, `BV_s` từ max dBu @ 20/50 Hz, `E_0/S_0` từ `L_p`), 1 tham số vô định (`r_core`), khởi tạo lõi phi tuyến bằng **Chan model** (`B_r, B_s, H_c` theo họ thép lõi từ bảng Sowter JAES 1987) + **`SINTEF/PHSI`** (`MIT`, arXiv 11/2026) để fit PHS từ quỹ đạo tổng hợp `ngspice`.

4. **Khóa sổ dứt điểm các dòng `exhausted: no` trong `coverage.tsv`:** Chốt bộ 3 công cụ vận hành mới: **`I-CAN-hack/pdf-mcp`** (`MIT`, render PDF datasheet/sơ đồ thành PNG cho agent nhìn trực tiếp), **`clanker-lover/spicebridge`** (`GPL-3.0`, run-only `ngspice` MCP 28 tool), và **`qkal/Canny`** (`MIT`) / **`TejasViswa/nullius`** (`MIT`) làm Stop hook khóa bằng chứng chống agent báo xong khống.

5. **Chốt danh sách "Không tồn tại bản mở trên Internet" (Verified Absences):** Giúp Claude đóng `exhausted: yes` ở mục biến áp/vari-mu/opto động học, dừng đốt quota tìm những kho CSV mở hiện không tồn tại.

## 1. Kho Dữ Liệu Linh Kiện Đo Rộng Nhất (Biến Áp, Đèn Vari-Mu, Opto, Bán Dẫn Cổ)

### 1.1. Biến áp âm thanh & Vật liệu lõi từ mềm

| Tên & URL nguồn gốc | Chủng loại & dải điểm làm việc đo được | Định dạng | Giấy phép / ToS | Giá trị với GMK & Bẫy kỹ thuật | 
| ----- | ----- | ----- | ----- | ----- | 
| **Sowter — Soft Magnetic Materials for Audio Transformers (JAES 1987)** — [GAVS.pdf](https://www.google.com/search?q=https%3A%2F%2Fwww.sowter.co.uk%2Fpdf%2FGAVS.pdf) | Mumetal (Standard/Plus/Supermumetal), Permalloy, Radiometal (50% Ni-Fe), thép silic dị hướng M2–M7, hợp kim vô định hình. Có bảng số thực: `μ_i` (60k–140k @ 0.4 A/m), `μ_max` (240k–350k), `Bsat = 0.77 T`, `Brem = 0.45–0.5 T`, `Hc = 0.55–1.0 A/m`, tổn hao trễ tại `Bsat` (0.9–3.2 J/m³·chu kỳ), tổn hao tổng @ 0.1 T / 50 Hz (0.35–0.7 mW/kg), hệ số méo theo mật độ từ thông, `μ(B)`, `μ(f)`, FR/phase theo tải thứ cấp. | PDF (JAES Vol. 35, No. 10, tr. 760–777) | Bài báo AES/JAES có bản quyền (Sowter đăng công khai); không có license dữ liệu mở (`ĐOÁN` nếu tái phân phối) | Nguồn vật lý lõi biến áp âm thanh giá trị nhất để cấp `Bsat`/`Brem`/`Hc` cho lõi Mumetal & thép silic. **Bẫy:** Không có CSV sẵn; đồ thị phải số hóa qua WebPlotDigitizer. | 
| **Carnhill / OEP N35A002F Datasheet (Issue 7)** — [N35A002F.pdf](https://www.google.com/search?q=https%3A%2F%2Fcarnhill.co.uk%2Fwp-content%2Fuploads%2F2019%2F07%2FN35A002F.pdf) | Biến áp ngõ ra âm thanh 3.5 W, `40 mADC` max. Công bố đầy đủ trên cùng 1 tờ: `L_leak = 115 mH` typ @ 1 kHz / 0.1 V; `C_w = 300 pF` typ @ 20 kHz / 0.1 V; bảng OCL & DCR (±15%) các tổ hợp tap; đồ thị FR @ 0 dB (10 Hz–100 kHz) tải 4/8/15 Ω. | PDF (2 trang) | Datasheet độc quyền hãng (`ĐOÁN` cho tái phân phối — chỉ trích số liệu) | Hiếm hoi công bố đủ `L_leak`, `C_w`, `OCL`, `DCR` và FR. **Bẫy:** Chỉ đo ở 1 mức (0 dB / 0.1 V); không có đường THD bão hòa, không có vòng B-H, chưa lấy được PDF dòng Carnhill VTB. | 
| **Princeton MagNet** — [GitHub: PrincetonUniversity/magnet](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2FPrincetonUniversity%2Fmagnet) | Vật liệu lõi từ công suất (ferrite, hợp kim; dạng sóng kích thích & đáp ứng cho mô hình hóa B-H và tổn hao lõi). | Python, Jupyter, MATLAB; web dataset `mag-net.princeton.edu` | **MIT** (xác minh trên repo GitHub); license bộ dữ liệu web chưa mở trực tiếp (`ĐOÁN`) | Bộ benchmark mở mạnh nhất để kiểm tra bộ giải từ trễ. **Bẫy:** Dải tần công suất (kHz–MHz, ferrite/lõi bột), không phải lá thép Carnhill/Lundahl ở 20 Hz–20 kHz. | 
| **Lundahl Catalogue 2020.05** — [Catalogue_20200514.pdf](https://www.google.com/search?q=https%3A%2F%2Fwww.lundahltransformers.com%2Fwp-content%2Fuploads%2Fcatalogue%2FCatalogue_20200514.pdf) | Dòng input/output/mic/interstage (`LL1517`, `LL1524`, `LL1539`, `LL1555`, `LL1560`, `LL1582`, `LL2811`, `LL5402`, `LL7401`): tỉ số vòng và mức tối đa @ 50 Hz (`+13` đến `+34 dBU`). | PDF | Catalogue hãng (`ĐOÁN` cho tái phân phối) | Nguồn chuẩn cho tỉ số vòng & mức đỉnh LF 50 Hz. **Bẫy:** Mới kiểm snippet mục lục; các thông số `Lp`/`LL`/`Cw`/THD chi tiết từng mã → `ĐOÁN`. | 
| **Transformer & Inductor Design Handbook Ch. 2** — [UNC Charlotte PDF](https://www.google.com/search?q=https%3A%2F%2Fcoefs.charlotte.edu%2Fmnoras%2Ffiles%2F2013%2F03%2FTransformer-and-Inductor-Design-Handbook_Chapter_2.pdf) | Thép silic M6 (97% Fe/3% Si), Supermendur, Metglas 2714AF (vô định hình), Vitroperm 500F (nanocrystalline). Vòng B-H ở DC / 10 Hz & bảng so sánh. | PDF sách | Có bản quyền (Marcel Dekker, 2004) — chỉ đọc tham khảo | Chuẩn hình dạng vòng B-H cho M6 & vô định hình. **Bẫy:** Có bản quyền, chỉ là hình vẽ PDF. | 
| **FEMM Material Library (`matlib.dat`)** — [FEMM Manual PDF](https://www.google.com/search?q=https%3A%2F%2Fwww.femm.info%2Fdoku%2Flib%2Fexe%2Ffetch.php%3Fmedia%3Dfemm-qt%3Adocs%3Amanual.pdf) | Chứa thư viện vật liệu từ tính (thép silic, hợp kim Ni-Fe). | `.dat` + PDF | Chưa xác minh trực tiếp license FEMM (`ĐOÁN`) | Đáng kiểm tra trực tiếp file `matlib.dat` để lấy bảng điểm B-H thép silic/Ni-Fe. **Bẫy:** Danh sách hợp kim cụ thể trong `matlib.dat` chưa mở trực tiếp (`ĐOÁN`). | 

### 1.2. Đèn điện tử & Đèn Vari-Mu

| Tên & URL nguồn gốc | Chủng loại & dải điểm làm việc đo được | Định dạng | Giấy phép / ToS | Giá trị với GMK & Bẫy kỹ thuật | 
| ----- | ----- | ----- | ----- | ----- | 
| **Fotoelektronika PCC189 / ECC189 / 6ES8 SPICE Model** — [pcc189-spice-model.pdf](https://www.google.com/search?q=https%3A%2F%2Ffotoelektronika.com%2Fwp-content%2Fuploads%2F2024%2F08%2Fpcc189-spice-model.pdf) | Macro model đèn triode kép **vari-mu** xác nhận dùng cho **PCC189, ECC189, 6ES8, 7ES8**, gồm đặc tuyến DC, ngõ ra và **dòng lưới dương (grid splash current)**. | PDF (2 trang, tác giả Zabb Csaba) | Chưa thấy license mở trong bản xem trước (`ĐOÁN` — cần xin phép trước khi đóng gói) | Đánh trúng 2 mã vari-mu GMK đang thiếu (`6ES8`/`ECC189`) và có xét grid splash. **Bẫy:** Trình duyệt chỉ đọc được mục lục, chưa trích được phương trình/netlist; cần tải cục bộ để kiểm tra. | 
| **audio-projects / tube-models** — [GitHub: audio-projects/tube-models](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Faudio-projects%2Ftube-models) | Triode, pentode, tetrode (`ECC83`, `E188CC`, `EL500`, `EF80`, `ECC85`). Hỗ trợ Koren Triode, Koren New Pentode, **Derk / DerkE Pentode**; đọc `.utd` (`Ia`, `Is`, `Vg`, `Va`, `Vs`, `Vf`), fit cả `Ia + Is` (dòng lưới màn) và tính FFT THD 512 điểm. | TypeScript/Angular; nhận `.utd`, xuất SPICE `.SUBCKT` (ngspice/LTspice) | **KHÔNG có file `LICENSE` ở gốc repo** → **CHẶN copy code (`ĐOÁN`)** | Công thức ước lượng tham số Derk/DerkE pentode kèm dòng màn `Is` rất sát nhu cầu EF86/6BA6. **Bẫy:** Thiếu license, không có kho `.utd` vari-mu đi kèm, không có mô hình `Ig1` lưới dương. | 
| **dos4ever uTracer Notebook** — [Notebook.html](https://www.google.com/search?q=https%3A%2F%2Fwww.dos4ever.com%2FuTracerNotebook%2FNotebook.html) | Tài liệu kỹ thuật đo uTracer: vùng điện áp/dòng thấp (`0–50 V`, `1 μA–50 mA`), lưới mở rộng (`-100..0 V`), **bipolar grid loupe** (`-10..+5 V`, cấp tới `32 mA` đo `Ig` qua kênh screen cho triode), cao áp (`0–900 V`); ghi chú cụ thể cho EF86/PF86 (`Va 50–200 V`, `Vg -1..-4 V`). | HTML + mô tả chuẩn `.utd` | Sổ tay cá nhân Ronald Dekker; không có license mở (`ĐOÁN`) | Bóc trần các bẫy đo thực tế của file `.utd` cộng đồng (nhiễu lượng tử ADC trên EF86 khi `Ra > 1 MΩ`, điểm khởi phát dòng lưới ở `Vg > -0.5 V`, lỗi điểm đo đầu tiên) để GMK lọc nhiễu khi ingest `.utd`. | 
| **Frank's Electron Tube Data Sheets** — [6BA6.pdf (049)](https://www.google.com/search?q=https%3A%2F%2Ffrank.pocnet.net%2Fsheets%2F049%2F6%2F6BA6.pdf) · [6BA6.pdf (127)](https://www.google.com/search?q=https%3A%2F%2Ffrank.pocnet.net%2Fsheets%2F127%2F6%2F6BA6.pdf) | Datasheet gốc đèn pentode vari-mu **6BA6/EF93** (RCA/Philips). | PDF scan | Kho lưu trữ datasheet lịch sử; không có license dữ liệu mở (`ĐOÁN`) | Nguồn gốc tin cậy để số hóa đuôi cutoff dài của `6BA6/EF93`. **Bẫy:** PDF scan, phải tự số hóa qua WebPlotDigitizer. | 
| **Duncan's Amp Pages** — [spicevalves.html](https://www.google.com/search?q=https%3A%2F%2Fwww.duncanamps.com%2Fspicevalves.html) | Thư mục chia 3 nhóm (Rectifiers, Triodes, Pentodes/Beam Tetrodes; cập nhật `2025-08-31`). | HTML → `.inc`/`.lib` | Không ghi license mở trên trang chủ (`ĐOÁN`) | Nguồn tham chiếu nền cho đèn phổ thông (`12AX7`, `EL34`). **Bẫy:** Chưa mở trực tiếp từng subpage; độ phủ vari-mu & `Ig1` → `ĐOÁN`. | 

### 1.3. Opto-cell & Bán dẫn cổ (Germanium / JFET)

| Tên & URL nguồn gốc | Chủng loại & dải điểm làm việc đo được | Định dạng | Giấy phép / ToS | Giá trị với GMK & Bẫy kỹ thuật | 
| ----- | ----- | ----- | ----- | ----- | 
| **grwhitehead / germaniumbjts** — [GitHub: grwhitehead/germaniumbjts](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fgrwhitehead%2Fgermaniumbjts) | Transistor Germanium cổ **OC44** và **AC128**, trích tham số từ bài báo Holmes, Holters, van Walstijn (*DAFx-17*, 2017). | SPICE `.lib` (`germaniumbjts.lib`) | **MIT** (xác minh trực tiếp trên GitHub) | **Dùng được ngay** trong GMK (giấy phép thoáng). **Bẫy:** Là model SPICE đã fit sẵn từ DAFx-17, không phải CSV đo thô; cần kiểm tra dải DC/nhiệt độ bên trong `.lib`. | 
| **Vactrol VTL5C1–VTL5C4 Datasheet** — [Scribd mirror](https://www.google.com/search?q=https%3A%2F%2Fwww.scribd.com%2Fdocument%2F602351103%2Fdatasheet-vtl-opto) | **VTL5C1–VTL5C4**: `Vf = 1.65 V` typ / `2.0 V` max @ 20 mA, `I_LED max = 40 mA`, `C_cell = 5 pF`, `C_io = 0.5 pF`; VTL5C3 (`R_dark = 10 MΩ`, DR `75 dB`, `t_on = 2.5 ms`, `t_off = 35 ms`), VTL5C4 (`R_on = 125 Ω` @ 10 mA, `R_dark = 400 MΩ`, `t_on = 6 ms`, `t_off = 1.5 s`). Đồ thị truyền đạt đo ở **4 điều kiện lịch sử ánh sáng / nhiệt độ** (25°C tối 24h, 25°C 40 mA 24h, +50°C, -20°C). | PDF (6 trang) | Datasheet cũ của Silonex/PerkinElmer trên mirror (`ĐOÁN`) | Ghi rõ quy trình chuẩn hóa lịch sử ánh sáng (`RLH`/`RDH`) và trôi nhiệt. **Bẫy:** Bản snippet OCR trên Scribd có dấu hiệu rớt chữ `k` ở `R_on` của VTL5C3 (`5Ω` vs `5 kΩ` — **`ĐOÁN`**, bắt buộc kiểm lại PDF gốc); không có CSV động học attack/release. | 
| **LA-2A Objective Analysis (DAFx-12)** — [HUD Pure PDF](https://www.google.com/search?q=https%3A%2F%2Fpure.hud.ac.uk%2Fws%2Fportalfiles%2Fportal%2F140787498%2FAAM.pdf) | Phân tích quá độ attack/release của LA-2A (T4B). | PDF học thuật | Bài báo học thuật (`ĐOÁN`) | Tham khảo phương pháp đo T4B; không đi kèm bộ dữ liệu CSV/WAV mở. | 

## 2. Giải Pháp Kỹ Thuật Cho 3 Nút Thắt DSP Còn Kẹt

### 2.1. Khử Alias Có Trạng Thái Cho `rude_tube` (`P1_OD2` vượt ngưỡng `31 dB` ở 8× OS)

| Kỹ thuật / Repo & URL gốc | Cơ chế & Số liệu kiểm chứng | Giấy phép | Áp dụng cho `P1_OD2` & Bẫy cần né | 
| ----- | ----- | ----- | ----- | 
| **PolyADAA (DAFx26)** — Gabrielli & Squartini — [DAFx26_paper_47.pdf](https://www.google.com/search?q=https%3A%2F%2Fdafx26.mit.edu%2Fassets%2Fpapers%2FDAFx26_paper_47.pdf) | Thay nội suy tuyến tính của ADAA bằng Lagrange bậc `N=2, 3` tại các nút Chebyshev (`K=8, 16, 32`) + DCT-I (`kiss_fft`, float32). Với `tanh(9 sin)`: ΔSNR trung bình MIDI 69–108 đạt **`+24.54 dB`** (`N=3, K=8`) và **`+27.08 dB`** (`N=3, K=16/32` hoặc LUT 8192 điểm) so với ADAA-T chỉ `+10.6 dB`. Hard clip 3192 Hz: **`49.48 dB`** (+18.93 dB trên ADAA-T). Runtime 1 s @ 48 kHz (i7-1360P): `11.7–14.1 ms` (`K=8` hoặc `K=32 + LUT`). | Bài báo CC BY 4.0; repo `LOGUNIVPM/PolyADAA` **chưa thấy `LICENSE` trên raw (`ĐOÁN`)** | Triệt tiêu lỗi chia `x[n] ≈ x[n-1]` và **không cần nguyên hàm giải tích** (chạy trực tiếp trên LUT). **Bẫy:** Bản công bố chỉ cho phi tuyến **không nhớ (memoryless)** và cần look-ahead `x[n+N-1]`; dùng riêng vẫn hụt \~4 dB so với mức vượt 31 dB nên cần ghép 2× OS nếu tách được tầng tĩnh. | 
| **AA-IIR + Frequency Compensation (DAFx20in22)** — La Pastina & D'Angelo — [DAFx20in22_paper_4.pdf](https://www.google.com/search?q=https%3A%2F%2Fdafx2020.mdw.ac.at%2Fproceedings%2Fpapers%2FDAFx20in22_paper_4.pdf) | Dùng nhân IIR liên tục `H(s)` + bộ lọc bù nghịch đảo `H_comp(z)` cục bộ cho từng phi tuyến trong hệ có trạng thái. Định lý pha cực tiểu: cực thực đơn luôn ổn định; cực kép đòi `α < -3.21` (khắt khe hơn Nyquist `-1.57`). | Bài báo CC BY 4.0; code `ĐOÁN` | **CẢNH BÁO BẪY LỚN:** Trong chính thí nghiệm diode clipper của tác giả, ghép AA-IIR + `H_comp(z)` vào **Bilinear / Trapezoidal (TR)** làm **TĂNG nhiễu alias trên toàn phổ**! Chỉ cân nhắc trên Backward-Euler cực đơn; **đừng đưa vào vòng TR của nodal DK**. | 
| **WDF Arbitrary-Order ADAA (DAFx-20)** — Albertini et al. — [DAFx2020_paper_35.pdf](https://www.google.com/search?q=https%3A%2F%2Fdafx2020.mdw.ac.at%2Fproceedings%2Fpapers%2FDAFx2020_paper_35.pdf) | Áp ADAA bậc `p` tại nút gốc phi tuyến của WDF, đồng bộ sóng bằng `H_p(z)` và giãn chu kỳ `T̃_s = (1 + p/2) T_s`; dùng hàm Wright Omega `ω(x)` cho diode Shockley / cặp diode song song ngược. Đạt mức khử alias ở **2× OS tương đương 6× OS thường** (không cần vòng lặp Newton). | Bài báo CC BY 3.0 | Rất sạch nếu tầng overdrive là 1 nút diode đơn/đôi WDF. **Bẫy:** Không tổng quát trực tiếp sang **nhiều phi tuyến ghép nối** (đèn/BJT nhiều cực) trong cùng 1 khối DK. | 
| **Interpolation Filters for ADAA (DAFx24)** — Zheleznov & Bilbao — [Univ. of Edinburgh](https://www.google.com/search?q=https%3A%2F%2Fwww.research.ed.ac.uk%2Fen%2Fpublications%2Finterpolation-filters-for-antiderivative-antialiasing%2F) | Khảo sát nhân nội suy bậc ba (cubic) cho AA-IIR. | Bài báo CC BY 4.0 | **Kết luận loại trừ hữu ích:** Cubic chỉ cải thiện phi tuyến không nhớ; với **hệ có trạng thái**, mô phỏng và phân tích ổn định vẫn nghiêng về nội suy tuyến tính → không tốn công cài cubic AA-IIR cho `P1_OD2`. | 
| **Bẫy độ chính xác `float32` vs `float64` & điều biến tham số trong ADAA** — [Infinite Devices (12/2026)](https://www.google.com/search?q=https%3A%2F%2Finfinitedevices.org%2Fblog%2Fadaa-waveshaping-and-multi-stage-saturation-dsp.html) · [faustlibraries/aanl.lib](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fgrame-cncm%2Ffaustlibraries%2Fblob%2Fmaster%2Faanl.lib) | Phép chia `(F(x) - F(prevX)) / (x - prevX)` bị triệt tiêu thảm họa ở `float32`. Bắt buộc giữ `prevX`, `prevF`, `F(x)` ở **`float64`** (ngưỡng fallback midpoint \` | dx | < 1e-5`) và **tính lại `prevF\` trên đường cong mới ngay khi tham số thay đổi để tránh gai xung (click/spike). | 
| **`jatinchowdhury18/ADAA`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fjatinchowdhury18%2FADAA) & **`maxmarsc/libadawata`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fmaxmarsc%2Flibadawata) | `ADAA`: testbench JUCE so sánh ADAA1/ADAA2/LUT × 2×/4×/8× OS. `libadawata`: SIMD (`xsimd`) IIR-ADAA bậc 8–16 cho bộ dao động wavetable (`<-90 dB` artifact). | `ADAA`: **BSD-3-Clause**; `libadawata`: **MIT** (trừ thư mục `benchmarks/` là GPL-3 — **không copy**) | Hai repo C++ giấy phép thoáng tốt nhất để tham chiếu cài đặt ADAA / SIMD IIR-ADAA. | 

### 2.2. Lỗi `V-STRIP X` Treo Hồi Phục Sau Quá Tải `+24 dBFS` (`hph_validate.txt`, `Δ = 57.87 dB`)

*Chẩn đoán trước khi sửa:* Trong `hph_validate.txt`, sau xung quá tải `+24 dBFS`, khi tín hiệu về `-12 dBFS`, biên độ AC bị treo ở `-73.6 dBFS` thay vì `-15.2 dBFS`. Cần ghi log điện áp tụ nối tầng `v_c` và `v_gk` ngay tại thời điểm kết thúc `+24 dBFS` để tách 2 nguyên nhân gốc:

1. **Blocking distortion vật lý thật** ([Aiken Amps](https://www.google.com/search?q=https%3A%2F%2Fwww.aikenamps.com%2Findex.php%2Fwhat-is-blocking-distortion), [Rob Robinette](https://www.google.com/search?q=https%3A%2F%2Frobrobinette.com%2FTube_Guitar_Amp_Overdrive.htm)): dòng lưới dương nạp mạnh tụ nối tầng rồi khi hết quá tải đẩy đèn sâu vào vùng ngắt (cutoff), xả chậm qua `τ = R_g·C_c` (50–100+ ms, lâu hơn cửa sổ đo của `hph`, đặc biệt nếu điện trở kẹp lưới quá nhỏ ở `+24 dBFS` hoặc có vòng hồi tiếp âm mở hở).

2. **Trượt miền hội tụ Newton (bias-escape / exponential wall):** Bước nhảy mẫu lớn ở `+24 dBFS` làm warm-start `v_n[n-1]` văng sang vùng mũ cực lớn hoặc kẹt trong cutoff.

| Giải pháp & URL gốc | Cơ chế & Số liệu kiểm chứng | Giấy phép | Áp dụng cho GMK | 
| ----- | ----- | ----- | ----- | 
| **Capped-Step & New-Iterate Newton cho Nodal DK (DAFx-15)** — Holmes & van Walstijn — [PDF](https://www.google.com/search?q=http%3A%2F%2Fbenholmes.co.uk%2Ffiles%2FImproving%2520the%2520robustness_Holmes_van%2520Walstijn.pdf) | **Capped-Step:** Chặn \` | Δv_n | ≤ | 
| **SPICE `DEVpnjlim()` Junction Step Limiting** — [NGSPICE Manual](https://www.google.com/search?q=https%3A%2F%2Fwww.csd.uoc.gr%2F%7Ehy121%2F2013a%2Fdatasheets%2Fngspice-user-manual.pdf) | Chặn bước logarit cho `V_d`, `V_be`, `V_bc` trong vòng lặp Newton để `exp(V/(N·V_T))` không tràn float64 hoặc nhảy qua vùng ngắt phẳng. | BSD-3 / SPICE3 (kiểm header từng file trước khi tham chiếu) | Rất nhẹ, không đổi nghiệm hội tụ ở `-12 dBFS`. | 
| **WD Newton-Raphson / Extended Fixed-Point Port Adaptation** — Bernardini et al. ([IEEE TASLP 2021](https://www.google.com/search?q=https%3A%2F%2Fre.public.polimi.it%2Fbitstream%2F11311%2F1203185%2F1%2FWD_NR_TASLP_Bernardini_etal_2021_RG.pdf)) | Cập nhật trở kháng cổng tự do `Z_n ≈ dv_n / di_n` để giữ miền hội tụ bậc hai rộng khi có quá độ biên độ lớn. | Bài báo học thuật | Hữu ích nếu nhánh WDF (`wdf_compiler`) được đưa vào các tầng bão hòa mạnh. | 

### 2.3. Mô Hình Biến Áp 5 Tham Số Từ Datasheet (Khi Không Có Biến Áp Vật Lý Để Đo Bench)

Kiểm tra trực tiếp bài báo **Najnudel, Hélie, Roze, Müller (JAES 2021)** — [hal-03327510/file/main.pdf](https://www.google.com/search?q=https%3A%2F%2Fhal.science%2Fhal-03327510%2Ffile%2Fmain.pdf) (5 tham số fit cho cuộn Fasel: `r_coil = 15 Ω`, `r_core = 3.3e-6 Ω`, `E_0 = 13.09 J`, `S_0 = 4.32e-2 J/K`, `BV_s = 6.61e-6 J/(A·m)`):

* **4 nhóm tham số SUY ĐƯỢC từ datasheet biến áp âm thanh** (Lundahl/Carnhill/Jensen):

  * `r_coil` (`r1, r2`) ← **DCR** trên datasheet (VD: Lundahl LL1539 = `20 Ω`/cuộn).

  * `n_1 / n_2` ← **tỉ số vòng** (turns ratio).

  * `L_leak` (`L_1, L_2`) ← **điện cảm rò** & tần số cắt cao `f_3dB`.

  * `BV_s = μ_0 M_s V` ← ước lượng từ **mức tối đa trước bão hòa** (`V_rms` tại `f_min`, VD `+24 dBu @ 20 Hz` → `Φ_peak = √2·V_rms / (2π f_min)`).

  * Ràng buộc `E_0, S_0` ← từ **điện cảm không tải `L_p`** (hoặc trở kháng không tải ở 50 Hz).

* **1 tham số VÔ ĐỊNH nếu chỉ có datasheet:** `r_core` (độ rộng vòng trễ / tổn hao lõi) **không thể xác định duy nhất** từ 1 điểm `1% THD` nếu thiếu góc tổn hao (loss angle) hoặc vòng B-H đo được.

**Quy trình khởi tạo thực dụng không cần bench vật lý (2 bước mới):**

1. **Khởi tạo lõi bằng mô hình Chan (`tanh` hysteresis)** — [LTwiki Chan PDF](https://www.google.com/search?q=https%3A%2F%2Fltwiki.org%2Ffiles%2Fadventures_with_analog%2Fmagnetics%2FNonlinear_Transformer_Model_for_Circuit_Simulation.pdf): Nhận trực tiếp `B_r`, `B_s`, `H_c` (lấy theo họ vật liệu lõi Mumetal / Permalloy / M6 từ Bảng 3 của Sowter JAES 1987 ở Mục 1.1) + `A, L_m, L_g, N`. Không bị gián đoạn `sgn(dH/dt)` như Jiles-Atherton (Holters DAFx-16).

2. **Fit Port-Hamiltonian bằng `SINTEF/PHSI`** — [GitHub: SINTEF/PHSI](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2FSINTEF%2FPHSI) · [arXiv 2611.05031](https://www.google.com/search?q=https%3A%2F%2Farxiv.org%2Fhtml%2F2611.05031) (**MIT**, Python ≥ 3.11.5, phát hành 11/2026, trích dẫn trực tiếp Najnudel cho bài toán mạch điện): Chạy `ngspice` với mô hình Chan (hoặc vòng B-H số hóa) để sinh quỹ đạo tổng hợp `(v, i)` rồi dùng `phsi-models` fit ra hàm năng lượng/tiêu tán `(H, R, G)` gọn để chuyển sang bộ giải DK C++. *(Lưu ý: repo `JNaj/jaes_ferromag` chưa thấy file `LICENSE` trên raw → gắn nhãn **`ĐOÁN`**, không copy code).*

## 3. Khóa Sổ Các Mục `exhausted: no` — Host Đo S5, MCP Server, Connector & Anti-Cheat Harness

### 3.1. S5 — Host Đo & Kiểm Định VST3/CLAP Không Cần DAW

| Công cụ & URL | Stars / Issues / Push / License | OS / Runtime | Năng lực xác minh & Verdict cho GMK | 
| ----- | ----- | ----- | ----- | 
| **`hph` (`cyrillsemenov/headless-plugin-host`)** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fcyrillsemenov%2Fheadless-plugin-host) | `10★` / `0` / `2026-12-23` / **`MIT`** | Win/Linux/macOS; Rust (binary sẵn + GitHub Action) | **GIỮ LÀM CỔNG S5 CHÍNH.** Hỗ trợ VST3/CLAP/AU/LV2 + `hph mcp` + TOML regression suite: 9 bài kiểm định (block-size `1/63/256/1024`, Bode Farina, `thd_sweep`, `thdn`, `dynamics`, chaos fuzz `+24 dBFS`, RT-alloc, CPU/denormal). Đã bắt sống cả lỗi `V-STRIP X` lẫn `rude_tube`. | 
| **`synchain-oss/reaper-harness`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fsynchain-oss%2Freaper-harness) | `0★` / `3` / `2026-12-23` / **`MIT`** | **Windows x64 only**; PowerShell + Lua + REAPER 7.82 | **ĐÁNG DÙNG PHỤ TRÊN WINDOWS CI:** Chạy REAPER thật ở chế độ dummy audio để kiểm render null, bypass, save/reopen state, instance churn (JSON `schema: 1`). | 
| **`6ix-star/plugin-bench`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2F6ix-star%2Fplugin-bench) | `0★` / `0` / `2026-12-20` / `MIT` (link JUCE AGPLv3 khi build) | Windows-first; C++ JUCE + Python | **PHỤ / TÙY CHỌN:** Đo THD chẵn/lẻ (100 Hz / 1 kHz), attack/release 63%, sample-rate spread, dead controls. **Bẫy:** Block cố định 256 mẫu, không có bài overload/reset/block-size như `hph`. | 
| **`emulette/plughost`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Femulette%2Fplughost) | `1★` / `0` / `2026-12-23` / **`Apache-2.0`** | Win/Linux/macOS; Rust 1.92+ | **PHỤ:** `plughost check --json`, render offline WAV/MIDI/chain, `plughost mcp`. **Bẫy:** Không có bộ đo THD/FR/alias/overload. | 
| **`GareBear99/ARC-AudioBench`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2FGareBear99%2FARC-AudioBench) | `3★` / `0` / `2026-11-07` / **`MIT`** (API báo `NOASSERTION`, file `LICENSE` thật là MIT) | Python 3.9+ | **PHỤ:** Không phải plugin host; chỉ sinh tín hiệu & đóng gói JSON evidence pack từ WAV đã render. | 
| **`lucianodato/plugprobe`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Flucianodato%2Fplugprobe) | `1★` / `0` / `2026-10-15` / **`GPL-3.0`** (file `LICENSE` thật là GPL-3.0) | Win/macOS/Linux X11; C++/JUCE | **PHỤ (UI only, run-only):** Thế mạnh là tự động hóa GUI/chụp màn hình/video; không có bộ đo DSP. | 
| **`JonasGrunau/open_audio_analyzer`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2FJonasGrunau%2Fopen_audio_analyzer) | `23★` / `3` / `2026-10-06` / **`GPL-3.0`** | Win/Linux/macOS; C + Flutter + `oaa` CLI | **BỎ QUA cho S5 host** (chỉ phân tích file WAV loudness/true-peak EBU 3341/3342, không host plugin). | 
| **`JClones/VST3PluginAnalyzer`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2FJClones%2FVST3PluginAnalyzer) | `12★` / `0` / `2026-11-11` / `MIT` | Linux/macOS only; Qt GUI | **BỎ QUA cho CI:** GUI tương tác, không hỗ trợ Windows. | 
| **`kurumi1ksllq/plugin-lab`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fkurumi1ksllq%2Fplugin-lab) | `1★` / `1` / `2026-11-29` / **NO LICENSE** | Windows GUI only | **BỎ QUA:** Không có license, Windows GUI only. | 
| **`HART`** | *(Đính chính sau `docs/v4-review`)* **`MIT`** | C++ audio tests | **ĐÃ CHẠY THẬT BỞI CLAUDE:** Bắt 3/3 lỗi cài sẵn (`NaN`, `+18 dB`, đảo pha) trên engine Rude Tube; giữ làm `OPTION` cho C++ audio tests. | 

### 3.2. MCP Server & Connector (4 Nhóm Mục Tiêu)

| MCP Server & URL | Nhóm | Stars / Issues / Push / License | Năng lực xác minh & Verdict cho GMK | 
| ----- | ----- | ----- | ----- | 
| **`I-CAN-hack/pdf-mcp`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2FI-CAN-hack%2Fpdf-mcp) | PDF / Sơ đồ / Đồ thị | `84★` / `0` / `2026-10-19` / **`MIT`** | **NÊN THÊM NGAY.** Python + PyMuPDF 2: ngoài trích text/TOC, có **`get_page_image`** render từng trang PDF datasheet/schematic ra PNG tùy chỉnh DPI (mặc định 150) để agent nhìn trực tiếp sơ đồ mạch & đồ thị thay vì bị OCR làm hỏng số. | 
| **`clanker-lover/spicebridge`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fclanker-lover%2Fspicebridge) | SPICE (`ngspice`) | `54★` / `9` / `2026-04-06` / **`GPL-3.0`** | **ỨNG VIÊN `ngspice` MCP TỐT NHẤT (run-only OK).** Python + `ngspice`: 28 tool (AC, transient, DC op, băng thông/gain/công suất, Monte Carlo, ghép nhiều tầng, wizard tạo `.lib` từ datasheet). *Lưu ý kiểm 9 open issues trước khi dùng cho mạch đèn phi tuyến nặng.* | 
| **`hph mcp`** (trong `headless-plugin-host`) | Audio / VST3 QA | `10★` / `0` / `2026-12-23` / **`MIT`** | **NÊN THÊM NGAY.** Cho phép agent tự chạy đo Bode/THD/dynamics/fuzz trên `.vst3` qua stdio MCP. | 
| **`JPMarhefka/Partuno`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2FJPMarhefka%2FPartuno) | Linh kiện / BOM | `9★` / `6` / `2026-10-29` / **`Apache-2.0`** | **TÙY CHỌN (tốt hơn `pcbparts-mcp` cho linh kiện chân cắm/op-amp/tụ/trở):** Tự host MCP cho **DigiKey + Mouser** (cần API key riêng), giữ rõ trạng thái `meets`/`does_not_meet`/`unknown`. *Vẫn không có đèn/biến áp cổ.* | 
| **`octoco-ltd/sheetsdata-mcp`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Foctoco-ltd%2Fsheetsdata-mcp) | Linh kiện / Datasheet | `14★` / `2` / `2026-12-23` / `MIT` (proxy; SaaS ToS) | **CẢNH BÁO BẪY SAAS:** Gộp JLCPCB + Mouser + DigiKey và đọc bảng datasheet, nhưng gói miễn phí **chặn ở 25 datasheet/tháng** (gói API \$499/tháng) và vẫn không có linh kiện vintage/NOS. | 
| **`oniondas/SpiceMCP`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Foniondas%2FSpiceMCP) | SPICE (LTspice) | `7★` / `0` / `2026-11-09` / `MIT` | **BỎ QUA cho Linux CI** (đòi Windows + LTspice 26), nhưng **đáng học kiến trúc**: dùng SQLite giữ trạng thái tối ưu hóa (candidate ID, best-so-far, rollback) để LLM không bị trôi mạch. | 
| **`gtnoble/ngspice-mcp`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fgtnoble%2Fngspice-mcp) | SPICE | `20★` / `3` / `2025-04-13` / **NO LICENSE** | **BỎ QUA:** Không có license, bỏ hoang từ 04/2025, cần trình biên dịch D. | 
| **`w1ne/labwired-core`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fw1ne%2Flabwired-core) | MCU Co-sim | `221★` / `16` / `2026-12-23` / `MIT` | **BỎ QUA (lệch miền):** Mô phỏng firmware MCU (STM32/ESP32/RP2040), không phải mạch analog audio. | 
| **`momuandteasteam/aidaw`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fmomuandteasteam%2Faidaw) | DAW | `6★` / `14` / `2026-12-23` / `AGPL-3.0` | **BỎ QUA (lệch miền):** DAW làm nhạc/tách stem tiếng Nhật, không phải công cụ đo VST3. | 

### 3.3. Agent Skills & Anti-Cheat Evidence Harnesses (Chống Agent Báo Xong Khống)

| Repo & URL | Stars / Issues / Push / License | Năng lực xác minh & Verdict cho GMK | 
| ----- | ----- | ----- | 
| **`qkal/Canny`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fqkal%2FCanny) | `137★` / `1` / `2026-11-13` / **`MIT`** | **CHỐT CHẶN CHỐNG LÁO SỐ 1.** Node ≥ 22, 0 dependency, \~40 ms/hook (Claude Code & Codex CLI). Ghi sổ nhật ký append-only, **chặn `Stop`** nếu file code đã sửa mà chưa có lệnh kiểm khớp chạy PASS sau lần sửa cuối; bắt lỗi xóa/skip test và lệnh fail lặp lại; `canny replay` tái kiểm xác định. *(Tắt cloud judge Jev bằng cách không đặt `TYPESAFE_API_KEY`; lưu ý clone tag `v0.4.0` vì chưa lên npm).* | 
| **`TejasViswa/nullius`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2FTejasViswa%2Fnullius) | Verified `LICENSE` = **`MIT`** (raw) | Cổng xác minh bằng chứng không cần model cho Claude Code (được `Canny` dẫn như đối thủ ngang hàng nhẹ gọn). Đáng kiểm kèm `Canny` khi dựng bộ Stop hook cho kit gọn. | 
| **`somewheresystems/analog-to-vst`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fsomewheresystems%2Fanalog-to-vst) | `24★` / `0` / `2026-10-11` / **`MIT`** | **Gần GMK nhất trên thế giới mở:** Quy trình agent chuyển mạch analog → `ngspice` + nodal DK (≥576 kHz) → VST3/CLAP, chỉ cho ship khi khớp FR, nén, hài, động học và null từng mẫu. *Viết bằng Rust nên giữ stack C++/JUCE của GMK, chỉ mổ sẻ bộ ngưỡng & quy trình đối chiếu SPICE.* | 
| **`kunitoki/sonic-skills`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fkunitoki%2Fsonic-skills) | `30★` / `0` / `2026-05-21` / **`Unlicense`** | Bộ checklist Markdown cực sạch (`audio-dsp-review`, `audio-numerics-review`, `audio-artifacts-debug`, RT safety, denormal, click, alias, DC offset). Không có ràng buộc bản quyền. | 
| **`cwalo/audio-dsp-skills`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fcwalo%2Faudio-dsp-skills) | `4★` / `0` / `2026-12-07` / **`MIT`** | Skill `audio-dsp` kèm measurement harness Python mới cập nhật `12/2026`; đáng đối chiếu nhanh với harness của GMK. | 
| **`superwesleyhys-ux/factcircuit`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fsuperwesleyhys-ux%2Ffactcircuit) | `812★` / `9` / `2026-11-13` / **`MIT`** | Vòng kiểm chứng khẳng định/bằng chứng bất biến (`research_preview`). Hợp cho khâu thẩm định tài liệu/nguồn S0 hơn là Stop hook code. | 
| **`chutingyean/Agent-Cockpit`** — [GitHub](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fchutingyean%2FAgent-Cockpit) | `527★` / `0` / `2026-11-06` / `AGPL-3.0` | Bảng trắng chuỗi bằng chứng + MCP (run-only OK nhưng nặng hơn `Canny` cho CI/hook). | 
| **`PerryLink/dsh-research-report` & `dsh-rep-mcp`** | `223★` (`Apache-2.0`) | **BỎ QUA:** Gắn chặt vào DeepSeek Harness (`dsh`), không drop-in cho Claude Code/GMK. | 
| **`danielraffel/juce-agent-toolkit`** (`4★`, `MIT`) & **`EsionHsrahLatigid/juce-skills`** (`1★`, `MIT`) | `2026-03` / `2026-08` | **ƯU TIÊN THẤP / BỎ QUA:** Quá đặc thù cho `JUCE-Plugin-Starter`/Visage UI hoặc template nội bộ tác giả; không thêm nhiều giá trị so với skill hiện có của GMK. | 

## 4. Danh Sách "Chắc Chắn Chưa Có Trên Internet Mở" (Verified Absences — Đóng `exhausted: yes`)

Để Claude không tiếp tục đốt quota tìm kiếm lặp lại, vòng 4 xác nhận **không tìm thấy kho dữ liệu mở (`MIT`/`CC0`/`CC-BY`) nào** trên GitHub, Zenodo, OSF hay Glama đáp ứng các mục sau tính đến `2026-12-24`:

1. **Kho CSV/JSON đo thực tế biến áp âm thanh** (Carnhill VTB, Lundahl, Sowter, Cinemag, Jensen, UTC, Triad, Edcor, Hammond, Tamura, Haufe, Marinair) có đủ vòng B-H + THD theo mức/tần số + `Lp`/`LL`/`Cw`. Dữ liệu thực tế vẫn nằm rải rác trong PDF hãng và phải kết hợp trích bảng vật liệu lõi (Sowter JAES 1987) + số hóa.

2. **Kho `.utd`/CSV mở chứa đồng thời `Ia + Ig2 + Ig1` (dòng lưới dương)** cho nhóm đèn vari-mu (`6BA6/EF93`, `6386`, `6BC8`, `6ES8`, `6BJ6`, `6SK7`).

3. **Kho CSV/JSON đo động học attack/release và lịch sử ánh sáng (`RLH`/`RDH`)** của opto-cell (`VTL5C1/3/4`, `T4B`, `NSL-32`) ngoài 4 bản ghi Zenodo đã biết (`3824876`, `6497085`, `19720792`, `22668408`).

4. **Thư viện C++ giấy phép thoáng cài sẵn stateful ADAA cho đa phi tuyến ghép nối** (mạch đèn/BJT nhiều cực).

5. **MCP server chuyên tìm linh kiện cổ (NOS/đèn điện tử/biến áp âm thanh)** ngoài các kho linh kiện hiện đại (JLCPCB/Mouser/DigiKey).

## 5. Bảng Khóa Sổ Sẵn Cho `coverage.tsv` (Copy-Paste Cho Claude / Dev)

| Dòng `coverage.tsv` (PR #15) | Trạng thái cũ | Đề xuất V4 | Hành động cụ thể | 
| ----- | ----- | ----- | ----- | 
| \`S0 | source hunting\` | `exhausted: no` | **Cập nhật → `yes`** | 
| \`S2 | curve fitting: opto / transformer\` | `exhausted: no` | **Cập nhật → `yes`** | 
| \`S2 | opto cell / tube vari-mu data\` | `exhausted: no` | **Cập nhật → `yes`** | 
| \`S3 | DC/AC/THD simulation\` | `exhausted: no` | **Thử nghiệm** | 
| \`S4 | stateful antialiasing & overload\` | *(mở rộng)* | **Áp dụng** | 
| \`S5 | plugin validation & measurement\` | `exhausted: no` | **Cập nhật → `yes`** | 
| \`all | evidence/repro tracking\` | `exhausted: no` | **Cập nhật → `yes`** | 
| \`all | agent skills\` | `exhausted: no` | **Cập nhật → `yes`** | 
| \`all | MCP servers\` | `exhausted: no` | **Cập nhật → `yes`** | 

## 6. Kiểm Chứng Thực Chiến 3 MCP Scrape (`TinyFish` vs `Apify` vs `Bright Data`) & Dữ Liệu Sơ Cấp Mới Mở Khóa (2026-12-24)

### 6.1. Bảng Đối Đầu Thực Chiến Trên Đúng Mục Tiêu Sống Của GMK

Mỗi ô dưới đây bám sát **output thật** vừa chạy trực tiếp trong phiên:

| MCP Server & Tool | Bài test thực tế | Kết quả đo thật (Verbatim) | Phán quyết cho GMK S0 | 
| ----- | ----- | ----- | ----- | 
| **TinyFish** (`search`, `fetch_content`, `get_wallet`) | Quét 5 URL bị `google:browse` chặn + tìm Carnhill VTB + tìm `.subckt` vari-mu | `fetch_content` phá sạch `ayumi.cava.jp` (`4.44s`), `LOGUNIVPM/PolyADAA` (`2.95s`), `JNaj/jaes_ferromag` (`3.26s`), `hariel1985/InstaShadow` (`3.23s`), `duncanamps` (`2.15s`), `wa2ise.com/netcom/spice4.txt` (`1.87s`). `search` tìm ra ngay link gốc `carnhill_design_guide.pdf`. **Lỗi:** gặp `status: 465` trên `barryrudolph.com/.../carnhill_design_guide.pdf`. Giá từ `get_wallet`: số dư `$10.00`, `Fetch $0.001/URL`, `Search $0.005/query`, `Agent $0.016/step`, `Deep Research $2/run`. | **CHỌN LÀM MCP CHÍNH (MẶC ĐỊNH)** cho S0 search + đọc HTML/GitHub/text. Nhanh, sạch, tìm kỹ thuật vượt trội. | 
| **Apify** (`apify--web-fetch`, `apify--rag-web-browser`) | Mở `carnhill_design_guide.pdf` (5.4 MB, 26 trang) & `pcc189-spice-model.pdf` (635 KB) + search Carnhill | **`apify--web-fetch` (route `CALLISTO`) PHÁ ĐƯỢC HTTP 465**, trả `HTTP 200`, `5,413,826 bytes` → trích sạch 17 KB Markdown toàn bộ 26 trang Carnhill Design Guide (`6 unblocker units`). Với `pcc189-spice-model.pdf` (`10 units`), xác nhận toàn bộ công thức/đồ thị bên trong là **ảnh raster** (chỉ trích được tiêu đề). **`apify--rag-web-browser`** trả kết quả rác (Facebook post, 403 TE PDF, trang chặn JS). | **CHỌN `apify--web-fetch` LÀM DỰ PHÒNG PHÁ WAF & ĐỌC PDF LỚN** khi TinyFish gặp 403/465. **BỎ** `rag-web-browser`. | 
| **Bright Data MCP** (`scrape_batch`, `web_fetch`, `search_engine`) | `scrape_batch` 3 URL + `web_fetch` `carnhill_design_guide.pdf` + `search_engine(google)` | `scrape_batch` đọc tốt HTML (`ayumi`, `duncanamps`, `PolyADAA`), giữ nguyên link/tên file, hỗ trợ đọc tiếp miễn phí qua `snapshot_id`. **Lỗi:** `web_fetch` **timeout 45s** trên `carnhill_design_guide.pdf`; `search_engine` trả `{"organic":[]}` khi ghép `site:... OR site:... filetype:pdf` và trả nhiễu (Facebook + PDF lạc đề) trên query Carnhill thường. | **KHÔNG CẦN TRẢ PHÍ THÊM** nếu đã có cặp `TinyFish + Apify web-fetch`. | 

### 6.2. Dữ Liệu Sơ Cấp Mới Mở Khóa Đưa Thẳng Vào GMK

1. **Carnhill Transformers Design Guide Issue 1e (Audio Maintenance Limited, 26 trang — trích trực tiếp từ `barryrudolph.com/recall/manuals/carnhill_design_guide.pdf`):**

   * **`VTB 1148`** (gapped, 1U 35mm, clone LO1166) & **`VTB 9049`** (gapped, 2U 42mm): **`N1:N2 = 1+1 : 1.7+1.7`**, **`DCR P1:P2:S1:S2 = 6 : 6 : 20 : 20 Ω`**, gain `+4 dB` (200→600 Ω), `-2 dB` (200→150 Ω), `+10 dB` (50→600 Ω). → **Chốt luôn tranh chấp `MP573 #34`**: Carnhill gốc là **`1:1.7`** (không phải `1:1.5`).

   * **`VTB 9045` / `VTB 9045M`** (mic input): **`N1:N2 = 1+1 : 2+2`**, **`DCR P1+P2:S1+S2 = 24+24 : 130+130 Ω`** (`1k2→4k8 = +6 dB`, `300→4k8 = +12 dB`).

   * **`VTB 9046` / `VTB 9046M`** (line input): `N1:N2 = 2+2 : 1+1`, `DCR = 175:175:56:56 Ω`.

   * **`VTB 2280` / `2281`** (gapped/ungapped 600:600): `1+1:1+1`, `DCR = 21:21:21:21 Ω`; **`VTB 2290` / `2291`** (valve output 9k6:600): `DCR = 350:350:22:22 Ω` / `315:315:22:22 Ω`; **`VTB 9057` / `9070`** (ungapped 1:1.7): `DCR = 6:6:20:20 Ω`.

   * *Xác nhận lỗ hổng gốc:* Chính bản Design Guide 26 trang của Carnhill cũng **không ghi `Lp`, `L_leak`, `C_w`, hay THD bão hòa** → bắt buộc ước lượng/fit từ vật liệu lõi + đo/báo cáo phụ.

2. **Xác minh dứt điểm 3 repo từng bị `google:browse` chặn:**

   * **`LOGUNIVPM/PolyADAA`** (`4★`, 3 commits): chỉ có `README.md` + `polyADAA_shareable.m` (Matlab), **không có file `LICENSE`**, README ghi *"This code is free to use but please mention its author"* (không phải SPDX chuẩn → đọc thuật toán từ paper DAFx26, tự viết C++).

   * **`JNaj/jaes_ferromag`** (`0★`, 2 commits): **KHÔNG CÓ CODE** — chỉ chứa 6 file `.wav` demo (`bandpass_bass_dry.wav`, `bandpass_guitar_fc_*.wav`). Đóng dứt điểm, không tốn thời gian lục lại.

   * **`hariel1985/InstaShadow`** (`4★`, 17 commits): **`License: GPL-3.0`** (cấm chép C++ vào `.vst3` public của GMK), xác nhận dùng mô hình Port-Hamiltonian cho T4B (`H = q²/(2C)` cho EL panel + CdS `R = k·L^(-γ)` với `γ ≈ 0.7` + biến nhớ 2 pha nhả \~60 ms / 0.5–5 s + implicit trapezoidal + Newton 3–5 vòng + 2× OS).

3. **Kho tham số đèn SPICE mở khóa được:**

   * **`ayumi.cava.jp/audio/pctube/node48.html`**: Đã trích trọn bảng >100 đèn (`12AT7`, `12AU7`, `12AX7`, `6DJ8`, `6267(T)` = EF86 nối triode, `EL34(T)`, `6V6(T)`, `6L6(T)`, `EF39(T)` vari-mu). License trang web không ghi rõ → **`ĐOÁN`**.

   * **`duncanamps.com/spicevalvesp.html` & `spicevalvest.html`**: Xác nhận có **`EF86`**, **`12AT7`** & **`12AX7A` (bản `DM` có dòng lưới)**, `EL34`, `6V6`, `6L6`; **xác nhận KHÔNG có** `6BA6`, `6AS6`, `6386`, `6BC8`, `6ES8`. License → **`ĐOÁN`**.

   * **`wa2ise.com/netcom/spice4.txt`**: Có sẵn `.SUBCKT X6es8` (đèn vari-mu `6ES8` remote cutoff, chuẩn SPICE3f4) dùng để tham chiếu/đối chiếu với datasheet gốc (`ĐOÁN` license — không đóng gói nguyên văn vào repo public khi chưa kiểm bản quyền).

   * **`pcc189-spice-model.pdf`**: Xác nhận là PDF ảnh raster (635 KB) → muốn đọc phương trình + dòng grid splash của `ECC189`/`6ES8` phải render PNG bằng `I-CAN-hack/pdf-mcp` hoặc `pdftoppm`.

## 7. Bàn Giao Trực Tiếp Cho Phiên Claude Sau Khi Reset Quota (Hiện Trạng Repo Live & Giải Mã Sẵn Các Mục `queued`)

*(Cập nhật ngày 2026-12-23 từ việc đọc trực tiếp 2 repo live `guccigascon-afk/VSTRIPX_FINAL_ALL` & `guccigascon-afk/gmk-gears` và mở nguyên văn 4 nguồn sơ cấp nằm trong hàng đợi `queued` của `proposal_items.tsv`.)*

### 7.1. Bản Đồ Việc Claude Đang Làm & Sắp Làm (Đọc từ `NEXT_AGENT_PROMPT.md`, `STATE.md`, `HANDOFF.md`)

**Chính sách repo đã chốt:** Cả `VSTRIPX_FINAL_ALL` và `gmk-gears` giữ **PUBLIC** để giữ miễn phí GitHub Actions (và `gmk-gears` CI phát hành `.vst3` của `TS500`, `V-STRIP X`). Không chép code GPL vào mã C++ của kit/plugin; công cụ CLI/Python chạy ngoài thì dùng thoải mái.

| Mốc | Trạng thái & Nhánh live | Việc đang làm / tồn đọng cụ thể | 
| ----- | ----- | ----- | 
| **M1 (Đang chạy — Mũi 1)** | `gmk-gears` `feat/rude-tube-tube-cards` + `VSTRIPX_FINAL_ALL` `fix/solver-converge` | Dựng bộ giải Newton hội tụ bằng **Google Highway** (`Apache-2.0/BSD-3`) theo TDD, giữ `exp`/`log` riêng (vì bản Highway tốn thêm \~20% lệnh), sau đó sinh lại `rude_tube` và sửa lỗi thật `#42` (dừng rồi phát lại còn trạng thái cũ, lộ ra nhờ `DawDreamer`). Đích: `0` mẫu giải hỏng, null `≤ -100 dB`, `audit-4b` `39/39`, không ảnh hưởng `MP573`/`TS500`. *(Lưu ý: `wip_solver/NEXT.md` trên `fix/solver-converge` trả HTTP 404 — chưa push).* | 
| **Mũi 2 (`#35` Tool Coverage)** | `gmk-gears` `docs/tool-coverage` (`coverage.tsv`, `proposal_items.tsv`) | Đã xong `11/23` dòng `coverage.tsv`, còn `12` dòng `exhausted: no` và `9` mục `queued` trong `proposal_items.tsv`. Luật cứng của Claude: không tự viết thêm code kit cho hạng mục nào khi dòng tương ứng trong `coverage.tsv` chưa là `exhausted: yes`. | 
| **M2 (Parked — Kit gọn)** | `VSTRIPX_FINAL_ALL` `feat/kit-diet` (commit `1c7ad86`) | Đã xóa `abx`, `capability-audit`, `replay`, `import-cir`, `wire-diff` (→ `netgen`). Còn: (1) đổi `make_full`/`make_slim` sang `git archive`; (2) dọn dead code (`time`, `locked_sha`, `hdr_seen`, fixture trùng `ts500_r3`); (3) viết hướng dẫn chọn schematic S0/S1; (4) thay `ngfit2.py` (`fit_curve.py` 635→457 dòng, 27/27 ca fit, zener closed-loop worst error `72.90% → 1.16%`) sau khi chạy đủ selftest (Actions run `51330739741`) → mở PR vào `feat/v1-kit-and-vstripx`. | 
| **M3 (`TS500` — `#9`, `#32`)** | `docs/evidence_2026-12-23/checkpoint/srcaudit/report.md` | Đã audit schematic/PCB. Còn: bật lại bão hòa lõi `HD1` (`50 Hz +4 dBu H3 -92` vs `-57 dBc`), chỉnh zener H3 (lệch tới `5 dB`), xác minh mã OEP của `T2` (`LM 10 H`, `K` còn là placeholder), bỏ `--vfs-out 62.326` chỉnh tay. | 
| **M4 (`MP573` & `V-STRIP X` — `#10`, `#20`, `#34`, `#36`)** | Parked chờ M1–M2 | `MP573`: **Đã chốt tỉ số `T2` bằng tài liệu sơ cấp ở Mục 6.2** — Carnhill Design Guide Issue 1e xác nhận `VTB 1148`/`VTB 9049` là **`1:1.7`** (`DCR = 6:6:20:20 Ω`), không phải `1:1.5`. Còn `T2_SAT` H2 `-43` vs `-83 dBc` và chạy `os-pick --cpu-only`. `V-STRIP X`: CPU `~40%`, chưa có gate riêng, alias chưa chặn, MU524 harmonics chưa chấm, `#36` rớt `hph` hồi phục quá tải `+24 dBFS` (`Recovery delta = 57.87 dB`). | 
| **M5 (Kit 1.0 — `#25`, `#13`, `#14`)** | Chưa bắt đầu | Thử máy Windows sạch, cho LLM khác chạy trọn 1 gear với kit gọn, tag Kit 1.0. | 
| **Lệch tài liệu (`#12`)** | `HANDOFF.md` §0 + `gmk-gears/docs/NEXT_AGENT_PROMPT.md` | `HANDOFF.md` §0 vẫn ghi hash runtime cũ (`13e7168f`/`e9ad4ad8`) và ghi `gmk-gears` là "private" (thực tế đã public); `gmk-gears/docs/NEXT_AGENT_PROMPT.md` (`cdcaa86`) đã lỗi thời. | 

### 7.2. Giải Mã Sẵn Các Mục `queued` Trong `proposal_items.tsv` (Để Claude Cập Nhật Thẳng TSV Không Tốn Quota Đọc Lại)

| Mục trong `proposal_items.tsv` | Nguồn sơ cấp đã mở nguyên văn | Phát hiện cốt lõi (trích từ nguồn) | Khuyến nghị trạng thái cho `proposal_items.tsv` | 
| ----- | ----- | ----- | ----- | 
| **`wdf_compiler (DAFx26 paper 23)`** | [DAFx26_paper_23.pdf](https://dafx26.mit.edu/assets/papers/DAFx26_paper_23.pdf) (Chowdhury & Rau, CC BY 4.0) + repo `Chowdhury-DSP/wdf_compiler` (MIT) | Benchmark rất nhanh (RC Lowpass `1.21 ns/spl`, Diode Clipper `22.84 ns/spl`, Baxandall `8.58 ns/spl` trên Zen 4), **NHƯNG dính 3 rào cản chết người với GMK:** (1) **Footnote 2:** Trình biên dịch `wdf_compiler` viết bằng ngôn ngữ **`Jai` chưa phát hành công khai** (*"most readers of the paper will not be able to compile and modify wdf_compiler for themselves"*); (2) **§5:** chưa hỗ trợ đọc SPICE netlist; (3) Thư viện phi tuyến chỉ có diode (LambertW) và 1 triode bậc hai — **không có pentode (`EF86`/`6AS6`), không có biến áp phi tuyến, không có tầng nhiều cổng ghép chặt**. | **`REJECT / CLOSED`** — Đóng ngay, không thử cài trong CI. Chỉ tham khảo ý tưởng tách `Params`/`Impedances`/`State` gọn nếu cần. | 
| **`ADAA in the state update (Holters DAFx-19)`** | [Holters *Appl. Sci.* 2020, 10(1), 20](https://www.mdpi.com/2076-3417/10/1/20) (bản tạp chí mở rộng của DAFx-19, CC BY 4.0; mirror HSU-HH PDF: `applsci-10-00020-v2.pdf`, `DAFx2019_paper_4.pdf`; Julia repo `martinholters/ADAA_Examples.jl`) | Áp ADAA1 vào cả ngõ ra lẫn cập nhật trạng thái (`f_x(p(n))`) làm trễ hồi tiếp thành `1.5` mẫu → bù bằng cách tính ma trận rời rạc (`Ã, B̃, C̃, D̃`) ở tần số giảm **`f̃_s = (2/3) f_s`** trong khi chạy ở `f_s` (cần `≥ 2× OS`). Đạt khử alias tần thấp tương đương \~5× OS trên Diode Clipper & TS-808. **GIỚI HẠN QUYẾT ĐỊNH (§2, §4, §6):** Chỉ chạy khả thi khi phi tuyến có đầu vào **1 chiều (scalar `p(n)`)** hoặc tách được thành tổng hàm 1D; với đầu vào vector `K_u` chiều, bảng tra nguyên hàm cần **`2K_u - 1` chiều** (*"quickly becomes infeasible for larger `K_u` due to prohibitive memory requirements"*). | **`DONE (READ) — CẢNH BÁO GIỚI HẠN CHIỀU`** — **Không áp thẳng** lên tầng đèn đa cực `P1_OD2` (khi `K_u ≥ 2` + biến trở chạy sống). Chỉ thử nếu tách/giảm chiều `P1_OD2` về 1D, hoặc ưu tiên dùng cho tầng kẹp diode đơn (`TS500` zener / `rude_tube` clipper). | 
| **`Holters & Zolzer DAFx-16 JA`** | Xem Mục 2.3 (và bản tổng quan Jiles-Atherton rời rạc) | Mô hình JA vướng điểm gián đoạn `sgn(dH/dt)` và nhạy với khởi tạo từ đường B-H/THD; thiếu tham số vật liệu thật của Carnhill/OEP. | **`DONE (READ) — DEFER`** — Giữ lõi Chan + ưu tiên thử `SINTEF/PHSI` (Mục 2.3) nếu cần cải thiện biến áp, không đuổi theo JA thuần khi chưa có đường B-H đo thật. | 
| **`math_approx` (Chowdhury-DSP)** | `raw.githubusercontent.com/Chowdhury-DSP/math_approx/main/LICENSE` & `README.md` | Giấy phép **`BSD-3-Clause`** (hợp lệ tuyệt đối cho repo public), CMake `INTERFACE` header-only. Có xấp xỉ đa thức tùy chọn bậc cho `exp`/`exp2`/`exp10`/`expm1`, `log`/`log2`/`log10`/`log1p`, `sinh`/`cosh`/`tanh`, `Sigmoid`, **`Wright-Omega`**, và **`Dilogarithm`**. | **`READY FOR SOLVER`** — Chuyển ngay cho mũi `fix/solver-converge`: thử `exp`/`log` bậc thấp cho các vòng Newton đầu (giữ độ chính xác đầy đủ ở bước polish cuối) để đo tốc độ bằng `llvm-mca` v18. | 
| **`trailofbits/skills`** | `github.com/trailofbits/skills` (`9.0k★`, `CC-BY-SA-4.0`, 238 commits) | Ngoài `differential-review` & `mutation-testing` đã ghi nhận, kho còn 5 mục khớp trực tiếp với các việc đang mở của GMK: **`dimensional-analysis`** (soi lỗi lệch đơn vị vật lý trong công thức SPICE/DK), **`property-based-testing`** (ghép thẳng vào mục `queued` `Hypothesis`), **`open-sourcing`** (rà soát giấy phép & bổ sung file `LICENSE` đang thiếu ở cả 2 repo public), **`c-review`** / **`modern-cpp`**, và **`testing-handbook-skills`** (fuzzer/sanitizer/coverage). | **`DONE (READ) — CHỌN LỌC`** — Ghi nhận để áp dụng ở M2 (kit gọn) & bổ sung `LICENSE` cho 2 repo public. | 

### 7.3. Đoạn Lệnh Ngắn Gọn Dán Cho Claude Ngay Khi Reset Quota

```
Đọc https://github.com/guccigascon-afk/VSTRIPX_FINAL_ALL nhánh feat/v1-kit-and-vstripx, file gearmodkit/docs/NEXT_AGENT_PROMPT.md (mục "NỐI Ở BẤT KỲ ĐÂU"), đồng thời dùng file GMK_Enhancement_Proposal_v4.md (đặc biệt Mục 6 & Mục 7) để tiết kiệm quota:
1. Cập nhật ngay `proposal_items.tsv` trên nhánh `docs/tool-coverage` bằng kết quả đã đọc sẵn ở Mục 7.2: đóng `wdf_compiler` (REJECT: compiler viết bằng Jai chưa phát hành công khai + chưa có SPICE netlist/pentode), ghi cảnh báo giới hạn 1D cho `Holters DAFx-19 / Appl. Sci. 2020`, chuyển `math_approx` (BSD-3-Clause) sang mũi `fix/solver-converge`, và đóng mục đọc `trailofbits/skills`.
2. Ghi nhận tỉ số `MP573 T2` (`VTB 1148/9049`) = `1:1.7` (`DCR = 6:6:20:20 Ω`) từ Carnhill Design Guide Issue 1e (Mục 6.2) vào issue `#34`.
3. Không lập plan mới — làm tiếp đúng thứ tự M1 (`fix/solver-converge` + `rude_tube` + fix `#42`) → M2 (`feat/kit-diet` + selftest).

```

---

## 7. Bản Chốt Cuối Cùng Sau Đối Chiếu Live GitHub (`kit#33`, `gears#17`, `docs/v4-review`)

*(Xác minh trực tiếp qua GitHub MCP Server ngày 2026-12-24 từ `VSTRIPX_FINAL_ALL` commit `277cbc1f` / `1eeb8f71` và `gmk-gears` commit `6503009a` / `7d4b33da`.)*

### 7.1. Hiện Trạng Live Mới Nhất (Đã Merge & Đang Mở)

- **`VSTRIPX_FINAL_ALL` PR `#33` (`277cbc1f`, ĐÃ MERGE vào `feat/v1-kit-and-vstripx`):** Đã gộp xong cả **`feat/kit-diet`** (kit gọn) lẫn **`fix/solver-converge`** (bộ giải hội tụ, runtime mới **`1fd93046`**) và sửa lỗi `#42` (dừng/phát lại khởi tạo sạch engine).
- **`VSTRIPX_FINAL_ALL` PR `#32` (`1eeb8f71`, ĐÃ MERGE):** Đã cập nhật sổ `NEXT_AGENT_PROMPT.md` cho Đề xuất V4 (`#44`), chốt `MP573 T2 = 1:1.7` (`#34`) và chốt nguyên nhân gốc `V-STRIP X` (`#36`).
- **`gmk-gears` PR `#14` (`8bca061a`) & PR `#15` (`76465336`):** ĐÃ MERGE vào `main`.
- **`gmk-gears` PR `#17` (`6503009a`, ĐANG MỞ — `feat/rude-tube-tube-cards`):** Rude Tube chạy trên bộ giải hội tụ `1fd93046` + đồng bộ runtime cho `MP573` & `V-STRIP X`:
  - `0/104` mẫu giải hỏng (13 cấu hình × 8 điểm); dừng/phát lại sạch; `verify-cpp 52/52`; `audit-4b 39/39` (trước là `32/39`); `pluginval 10` PASS trên Linux.
  - CPU stereo (% của 1 lõi) giảm **3,2–4,5×**: triode 1 kHz `-18 dBFS` **`89 → 20%`**, triode 15 kHz `0 dBFS` **`195 → 55%`**, `P1_OD2` 15 kHz `0 dBFS` **`216 → 59%`**.
  - `MP573` null không đổi (`-144,07 dB`, 5 báo cáo chạy lại khớp); `V-STRIP X` bit-identical cả 3 chế độ chất lượng.
  - Còn mở trên PR `#17`: `P1_OD2` aliasing `-39,5 dBc @ 8× (3,1 kHz, 0 dBFS)`; chưa chạy lại 4 điểm phân vùng `+6 dBu`, `audit-diff`, `os-pick` cho `P1_OD2`; `S008` chưa nghe; Rude Tube chưa build Windows CI.
- **`gmk-gears` nhánh `docs/v4-review` (`7d4b33da`):** Claude đã trả lời từng dòng V4 trong `proposal_items.tsv` và tìm ra nguyên nhân thật của `#36` (`checkpoint/vsx_recovery/README.md`).

### 7.2. Ba Đính Chính Từ Phản Biện Thực Nghiệm Của Claude (`docs/v4-review`)

1. **Rút lại đề xuất `Capped-Step / New-Iterate Newton` cho `#36` (`V-STRIP X`) và `#37` (`rude_tube`):**
   - `rude_tube #37` có nguyên nhân là giới hạn số vòng lặp trong `bridge.py` — đã xử lý triệt để ở `kit#33` (`0/104` mẫu lỗi).
   - `V-STRIP X #36` (`0` mẫu giải hỏng; `ngspice` cùng netlist `42b27d1c` cũng câm ~0,6 s) là do khối **`MP573`**: tụ `C24` nạp `-13,3 V` khóa `Q4` (`V_be` xuống `-51,8 V` trong model) vì **model thiếu đánh thủng ngược B-E (`V(BR)EBO`)** trên `Q4–Q6`.
   - **Số liệu datasheet bổ sung ngay cho bước TDD của M4 (`#36`):** Theo datasheet chính hãng onsemi/Fairchild (`BC550C_D` & `2N6488G`), mức trần/sàn đảm bảo **`VEBO = 5,0 V`** cho cả **`BC550C`** (`Q4`, `Q5` — lưu ý `BC546/547` là `6 V`, còn `BC548/549/550` là `5 V`) và **`2N6488`** (`Q6`). *(Lưu ý: `5,0 V` là ngưỡng min datasheet; điện áp đánh thủng avalanche thực tế của tiếp giáp B-E silicon planar thường cao hơn sàn này, nằm trong khoảng `6–9 V` như dải nhạy mà Claude đã thử trong `vsx_recovery/README.md`.)*
2. **Đính chính `MP573 T2` (`#34`):** Linh kiện thực tế trong máy là **`VTB 1847`** (Carnhill Design Guide Issue 1e trang 3, loại dây ra — cùng thông số `N1:N2 = 1+1:1.7+1.7`, `6:6:20:20 Ω` như `VTB 1148/9049`). **Giữ nguyên DCR đo thực tế `8:8 / 21:21 Ω`** trong netlist, không ghi đè bằng số danh định `6:6:20:20 Ω`.
3. **Đính chính `HART`:** Rút lại câu *"HART không tồn tại"* — Claude đã chạy thật `HART` (`MIT`) trên engine Rude Tube và bắt `3/3` lỗi cài sẵn.

### 7.3. Giải Mã Sẵn 5 Mục Còn `queued` Trong `proposal_items.tsv` (Kèm Trích Đoạn Nguyên Văn)

Những mục này Claude **chưa mở đọc** trong `docs/v4-review` (`status = queued`), nay đã có nguyên văn nguồn sơ cấp để đóng/chuyển trạng thái ngay không tốn quota:

| Mục còn `queued` trong `proposal_items.tsv` | Nguyên văn trích từ nguồn sơ cấp | Khuyến nghị cập nhật `proposal_items.tsv` |
| :--- | :--- | :--- |
| **`wdf_compiler` (DAFx26 paper 23)** | [DAFx26_paper_23.pdf](https://dafx26.mit.edu/assets/papers/DAFx26_paper_23.pdf) p.3 Footnote 2: *"The wdf_compiler executable is written in the Jai programming language... At the time of writing, Jai is not yet publicly available. While the authors regret that most readers of the paper will not be able to compile and modify wdf_compiler for themselves..."*; p.6 §5: *"further research has already begun to explore automated translation of a circuit 'netlist'"*; p.3 §3.2.4: chỉ có diode (LambertW) + 1 triode. | **`NO` / `closed`** — Compiler khóa trong ngôn ngữ `Jai` chưa phát hành công khai; chưa đọc SPICE netlist; không có pentode/biến áp. |
| **`ADAA in the state update` (Holters DAFx-19 / *Appl. Sci.* 2020)** | [MDPI 2076-3417/10/1/20](https://www.mdpi.com/2076-3417/10/1/20) §2 & §6: *"The presented approach for aliasing reduction generalizes the approach of [10] to all nonlinear systems that can be cast in a way that the nonlinearity takes scalar or very-low-dimensional input."* + *"quickly becomes infeasible for larger [K_u] due to prohibitive memory requirements."* | **`NO` / `closed` cho `P1_OD2` đa cực** — Không áp thẳng lên tầng đèn nhiều cực ghép chặt trừ khi tách/giảm chiều về 1D. *(Giữ `OPTION` nếu có tầng kẹp diode 1D đơn).* |
| **`V4: PolyADAA (DAFx26)`** | Đã đọc ở Mục 2.1: memoryless only, cần look-ahead `x[n+N-1]`, repo `LOGUNIVPM/PolyADAA` chỉ có file Matlab và không có file `LICENSE` SPDX. | **`NO` / `closed`** — Không giải được mạch có trạng thái `P1_OD2`. |
| **`math_approx` (Chowdhury-DSP)** | [github.com/Chowdhury-DSP/math_approx](https://github.com/Chowdhury-DSP/math_approx): `BSD-3-Clause`, CMake `INTERFACE`, có `exp`/`log` tùy chọn bậc + `Wright-Omega`. **Cảnh báo gốc trong README:** *"primarily tested with single-precision floating-point numbers. It is possible (maybe even likely) that most of the approximations do not achieve sufficient accuracy for double-precision computations."* | **`NO` / `closed` (hoặc `LATER`)** — Bộ giải GMK chạy `double` và đã đạt giảm CPU 3,2–4,5× ở `kit#33`; `math_approx` tối ưu cho `float32`, không cần đưa vào lúc này. |
| **`trailofbits/skills`** | [github.com/trailofbits/skills](https://github.com/trailofbits/skills) (`9.1k★`, `CC-BY-SA-4.0`, commit `c8b8821`, 238 commits): ngoài `differential-review` & `mutation-testing`, có **`dimensional-analysis`** (unit mismatches/formula bugs), **`property-based-testing`** (Hypothesis), **`open-sourcing`** (licensing/secrets/CI — hợp rà soát thiếu `LICENSE` ở 2 repo public), **`c-review`**, **`modern-cpp`**. | **`DONE` (đã đọc danh sách plugin)** — Đánh dấu đọc xong; chỉ rút `open-sourcing` / `property-based-testing` / `dimensional-analysis` khi cần ở M3–M5. |

### 7.4. Câu Lệnh Chốt Dán Cho Claude (Đúng Trạng Thái Sau `kit#33` & `gears#17`)

```text
Đọc `GMK_Enhancement_Proposal_v4.md` Mục 7 (đã đối chiếu trực tiếp với `kit#33` `277cbc1f`, `gears#17` `6503009a` và `docs/v4-review` `7d4b33da`), không lập plan mới:
1. Đóng nhanh 5 mục còn `queued` trong `proposal_items.tsv` bằng nguyên văn Mục 7.3 (`wdf_compiler` REJECT do Jai chưa mở; Holters stateful ADAA + `PolyADAA` đóng cho `P1_OD2` đa cực; `math_approx` cảnh báo `float32` + solver đã nhẹ 3,2–4,5×; `trailofbits/skills` đã đọc xong mục lục).
2. Khi `gears#17` xanh CI thì merge (đồng bộ runtime `1fd93046` vào `main`), rồi đi tiếp đúng thứ tự M3 (`TS500`: `CubicAdaa.h` float64 check + bật lại `HD1` + OEP `T2`) → M4 (`V-STRIP X #36`: TDD đánh thủng ngược B-E cho `Q4–Q6` với sàn datasheet `VEBO = 5,0 V` cho `BC550C` và `2N6488`).
```
