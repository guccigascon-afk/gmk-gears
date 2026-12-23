# EMI REDD.47 → Rude Tube (GroupDIY) | Sổ

Sổ duy nhất của Project. Bảng Netlist và mục Block do `gmk.py lock` ghi; phần còn lại viết một lần, sửa khi đổi.

## Gate

Netlist hiện hành = dòng cuối bảng Netlist. `map:` = fixture cho `spice`/`dk` (`check` đếm PLACEHOLDER/PROXY/UNVERIFIED).
`lib:` = model SPICE (`init` chép `audio_std.lib` của kit; nhãn `src=` tra sổ Project rồi sổ kit). `dsp:` cần từ giai đoạn DSP:
mỗi mục là `header[+sync_map][@BOARD]` (thiếu `@BOARD` thì dùng `board:`); `<…>` = chưa điền, `check` bỏ qua.
`dsp_src:` = mọi file nguồn DSP sản phẩm (glob được; cộng `lib:`): `--release` đòi evidence mang `# dsp sha256` của đúng các file này.

- board: MAIN
- map: sync_map.tsv
- lib: spice/models.lib
- sources: sources/manifest.tsv
- dsp: dsp/source/rudetube_dk.h@MAIN
- dsp_src: dsp/source/*.h dsp/source/*.cpp
ACCEPT_SRC S008: UralTone REDD.47 build guide has 46 photos capped at 11 by kit-fetch; full schematic and BOM are verified in local PDFs (emi_redd47_manual, gar_redd47_bom)

## Netlist (nguồn duy nhất)

| Tên | File | sha256 (8) | Ngày | Từ |
|---|---|---|---|---|
| R1 | `netlist/REDD47_R1.net` | 3c87621d | 2026-12-18 | golden |
| R2 | `netlist/RUDETUBE_R2.net` | e169eae2 | 2026-12-18 | R1 |
| R3 | `netlist/RUDETUBE_R3.net` | 6af5ed79 | 2026-12-18 | R2 |
| R4 | `netlist/RUDETUBE_R4.net` | c22cece7 | 2026-12-18 | R3 |
| R5 | `netlist/RUDETUBE_R5.net` | 771c1a40 | 2026-12-20 | R4 |
| R6 | `netlist/RUDETUBE_R6.net` | 7bb426ae | 2026-12-23 | R5 |
| R7 | `netlist/RUDETUBE_R7.net` | 850ee2a6 | 2026-12-23 | R6 |

## Đích và cách đo (chốt một lần)

- Tham chiếu:
  - Donor (verified primary): `sources/raw/EMI_REDD47_Manual.pdf` (Ref. REDD.M47 pp.1–6, Schematic Originally REDD.47/C1/1 redrawn by J.H. p.7); `sources/raw/Red47_BOM_DOC_v1.2.pdf` (BOM pp.2–4, PSU/XFMR p.5); `sources/raw/EF86_Philips.pdf` (pp.1–5); `sources/raw/E88CC_JJ.pdf` (pp.1–2, `evidence/curve_E88CC.txt`). **Lưu ý `sources/raw/*.pdf`:** Các file PDF nhị phân gốc nằm bên ngoài archive workspace này (external); toàn bộ đường cong/thông số trích xuất và sha256 được ghi nhận trong `sources/manifest.tsv`, `evidence/`, và `DECISIONS.md`.
  - Target (Rude Tube GroupDIY): `https://wiki.diyrecordingequipment.com/projects/rude-tube-distortion-effect/` (line-level valve distortion unit based on vintage REDD 47; Drive & Bias controls; Triode / Pentode / Peak filter modes; DI input; switchable LPF; **thực tế R5 giữ mạng NFB đảo pha cục bộ `R8=330k / R9=1M6` quanh tầng V3 E88CC**). **ĐÃ GỠ CHẶN (`topic=45502`):** Không còn bị Cloudflare 403 chặn — người dùng đã cung cấp bản lưu đầy đủ 10 trang `rude_tube_45502_full.md` cùng 14 ảnh schematic/BOM/PCB/PSU (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, `cv-sqash-modes.jpg`, `Rude Tube Manual Build MAJ1 V1.0 Mainboard BOM.jpg`, v.v.) và đã đối chiếu trực tiếp để dựng `RUDETUBE_R5.net`. Riêng `topic=47485` chưa có bản lưu ngoài.
- Sound brief:
  1. Máy méo đèn line-level gốc REDD.47, dùng tầng méo 6AS6 (V2) giữa EF86 (V1) và E88CC song song (V3), giữ hồi tiếp âm đảo pha `R8=330k / R9=1M6` quanh V3.
  2. Núm **Drive** (`1MA`, sau công tắc Overdrive 3 mức `3x330k`) đẩy tầng V2 6AS6 từ ấm nhẹ bậc 2 sang vỡ dày, giữ độ bám transient ở mức nhẹ và nén mềm khi ép mạnh.
  3. Núm **Bias** (`10kA` || `2k5` meter) dịch điểm làm việc DC ở cathode V2 để đổi tỷ lệ hài chẵn/lẻ (méo bất đối xứng vs đối xứng).
  4. Công tắc **Mode (`TR`/`P1`) + Peak (`PK1..PK4`)**: Triode êm mượt (gain thấp hơn, méo mềm), Pentode gai góc giàu hài (gain cao), Peak tạo đỉnh cộng hưởng mid/high qua `C_PK1..C_PK4` và `L1=100 mH` (`TK4425-ND = Toko 181LY-104J`).
  5. Bộ lọc **LPF** bật/tắt (`220n` theo bản vẽ, R6; `680p` ở R5 là sai) gọt gai tần số cao giữa tầng V1–V2; biến áp vào `T1` (`Sowter 3528 1:1.5`) và ra `T2` (`Edcor XS1100 4:1`, post #78) giữ trọng lượng dải trầm và độ dày iron.
- Điều kiện: Donor REDD.47 kiểm ở tải `OUT_HOT,OUT_COLD=200` Ω, `S1=LO/HI/MID` (34/40/46 dB), `VR1=0.5`, `f=1 kHz`, mức `-40..-10 dBu` (ra `-1..+22 dBu`). Rude Tube (S2) kiểm ở mức line `-30..-10 dBu`.
- Mốc mức của donor: EMI REDD.47 Manual p.1–2: danh định `0 dBm` vào 200 Ω (+6 dBm không tải), quá tải mềm từ ~`+14 dBm`; `HT = 290 V` (p.7, post #176); gain 34 / 40 / 46 dB (`S1=LO/HI/MID` đo bằng `spice ac`: +33.05 / +38.93 / +44.45 dB vào 200 Ω, bù thêm ~1–2 dB qua `VR1`).

## Bản đồ linh hồn (AGENTS › HW)

| Khối linh hồn | Tai nghe gì | Đại lượng + mức | Dữ liệu cần | Số đích có (nguồn) |
|---|---|---|---|---|
| V1 EF86 (Pentode) | Gain lớn, méo mềm bậc 2 chuyển bậc 3 khi ép | DC OP, THD `-40..-10 dBu` @1 kHz | Đường cong Ia/Ig2(Va,Vg1,Vg2) + dòng lưới | `EF86_Philips.pdf` p.2–3 (external PDF); `models.lib` `EF86` (`codex_tubes`, **UNVERIFIED**, single-anchor, dòng lưới: xem mục Đèn 2026-12-23) |
| V2 6AS6 (Pentode / Triode / Peak) | Tầng méo chính; đổi tính cách TR/P1 và cộng hưởng PK1..PK4 qua `L1=100 mH` | DC OP (`P_BIAS 10kA \|\| 2k5`), THD `-30..-10 dBu` | Đường cong `Ia/Ig2(Va,Vg1,Vg2)` + dòng lưới + `g3` suppressor | `6AS6_TungSol.pdf` p.1–5 (external PDF); `models.lib` `6AS6` (**UNVERIFIED**, 4-pin only — **không có chân `g3` suppressor dual-control**, max Ia err 4.82% / med 1.50%, dòng lưới: xem mục Đèn 2026-12-23) |
| V3 E88CC (2 nửa song song `V3A/V3B`, trước đây là `V2` ở R1–R4) | Dòng ra lớn lái biến áp, méo bậc 2 thấp khi nhỏ, cắt đối xứng khi overload | DC OP, THD tới `+22 dBu` | Đường cong `Ia(Va,Vg)` + dòng lưới khi quá tải | `E88CC_JJ.pdf` p.2 (external PDF) → `models.lib` `E88CC` (**UNVERIFIED** — plate curves visually read from JJ E88CC p.2, 26 pts, `evidence/curve_E88CC.txt`: max 8.06% / med 3.04%; dòng lưới: xem mục Đèn 2026-12-23) |
| T1 (`Sowter 3528`, 1:1.5) | Tỉ số nâng áp line, tải nguồn, méo lõi ở LF nếu mức line cao | FR 20 Hz–20 kHz, `Lm`, `DCR_P/S`, `K`, lõi `T1_SAT` | Datasheet Sowter 3528 (`Lm`, `DCR`, B-H) | Tỉ số `1:1.5` theo `b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg` / GroupDIY #45502 post #71; tham số tuyến tính trong `sync_map.tsv` (`T1_LM=40H`, `DCR_P=200`, `DCR_S=450`, `K=0.9995`) là **`PROXY`**; **bão hòa lõi B-H thực sự chưa đo (unmeasured)** |
| T2 (`Edcor XS1100`, 4:1) | Cộng hưởng trầm `C5 (1u theo bản vẽ, R6)` + `T2_LM`, méo lõi LF | FR @20 Hz (`ear`: 2.3 dB khi đổi `T2_LM` 80→40 H), THD @20 Hz | Datasheet Edcor XS1100 (`Lm`, `DCR`, B-H) | Tỉ số `4:1` theo GroupDIY #45502 post #78 (`rewired Edcor XS1100 to 4:1`); `DCR_P=208 Ω`, `DCR_S=60 Ω` theo datasheet chính hãng Edcor XS1100 (`sync_map.tsv`: `hãng`); `T2_LM=40H`, `K=0.9995` là **`PROXY`**; **bão hòa lõi B-H thực sự chưa đo (unmeasured)** |
| Mạng mod Rude Tube R5 (`Drive`, `OD`, `Bias`, `TR/P1/PK1..PK4`, `LPF 220n`, `L1=100 mH`, NFB `R8/R9`) | Đổi dải méo, độ bất đối xứng, đỉnh cộng hưởng Peak, lọc cao | Trị số R/C/L theo schematic & BOM gốc | Schematic & BOM Rude Tube (GroupDIY `topic=45502`) | **Đã xác minh từ archive người dùng cung cấp:** `rude_tube_45502_full.md` (10 trang) + 14 ảnh (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, `cv-sqash-modes.jpg`, `MAJ1 V1.0 Mainboard BOM.jpg`, posts `#8, #12-13, #71, #78, #83, #113, #127, #176, #217`). Riêng `L1 = 100 mH` (`DigiKey TK4425-ND = Toko 181LY-104J`, post #83) sửa lỗi in nhầm `100 uH` trên schematic, với `R_L1 = 182 Ω` (DCR max datasheet Toko `181LY-104J`) |

## Gap map

| Khối của đích | Donor có gì | Khoảng cách | Móc sẵn có | Phụ thuộc gap |
|---|---|---|---|---|
| Input stage (Line pad + `T1 1:1.5`) | `T1` (1:7) + `RTERM=100k` + `C13/R1` | R5 thêm Line pad `2k2/220R/2k2`, đổi `T1` sang `Sowter 3528 (1:1.5)` và thêm `R_G1=1M` | Node `T1_P_TOP`, `T1_P_BOT`, `T1_SEC` | `T1_LM` / `DCR` / B-H saturation (`PROXY` / unmeasured) |
| V1 EF86 + Interstage (`C_EF_OUT`, `LPF 220n`, `OD 3x330k`, `Drive 1M`) | `V1` EF86 pentode (`R2=100k, R3=392k, C3=470n, R4=1k`) | R5 đổi `R4=2k8`, giữ `C2=100u`/`R5=150`, thêm `C_EF_OUT=470n`, `C_LPF=220n` (bản vẽ; R5 dùng nhầm `680p`), `SW_OD` 3-step `3x330k`, `P_DRIVE=1M` | Node `V1_P`, `LPF_NODE`, `DRV_TOP`, `V2_G_IN` | `EF86` model (`UNVERIFIED`, grid-current `PROXY`) |
| V2 6AS6 + Mode/Peak/Bias | Không có ở donor REDD.47 | R5 thêm tầng méo V2 `6AS6` (`R_P2=100k`, `R_G2_2=330k`, `C_G2_2=220n`, `P_BIAS=10kA \|\| R_MTR=2k5`), công tắc 2x6 `TR/P1/PK1..PK4` (`C_K10=10u`, `C_PK1..4=680n/470n/220n/100n`, `L1=100 mH`, `R_L1=182 Ω` DCR (datasheet Toko max)) | Node `V2_G`, `V2_G2`, `V2_K`, `PK_L_TOP` | `6AS6` (`UNVERIFIED`, 4-pin only, thiếu `g3`), `R_L1` DCR proxy |
| Feedback & Output (`P_OUT 50kA`, `R8=330k / R9=1M6`, `V3 E88CC`, `T2 4:1`) | Overall NFB `R13/R14/R15/S1` + Local `R8/R9` + `V2` E88CC + `T2 7:1` | R5 gỡ NFB tổng (`S1/R13..R15`), giữ NFB đảo pha `R8=330k / R9=1M6`, đổi `P_OUT=50kA`, `C_INT=470n`, `T2` sang `Edcor XS1100 (4:1)` | Node `SUM_NODE`, `V3_P`, `T2_P` | `E88CC` (`UNVERIFIED`, grid-current `PROXY`), `T2_LM` / B-H saturation (`PROXY` / unmeasured) |
| HT Supply Decoupling (`R7` split cho DK 4-stage) | `R7=51k1` (`C1A=10u \|\| C1B=100n`) | R5 thực tế là `R7=20k \|\| 10u` (`C1A=10u`, `C1B=100n`); để tách 4-stage DK partition, netlist tách tương đương thành `R7A=44k \|\| 5u \|\| 50n` (V1) và `R7B=40k \|\| 5u \|\| 50n` (V2) | Node `HT`, `HT_V1`, `HT_V2` | Đã kiểm chứng trong NGSpice: `dưới 0.08 dB` AC delta so với nhánh chung `HT_AB` |

Đã tìm: EMI REDD.47 Manual + Schematic (`EMI_REDD47_Manual.pdf`), General Audio Research REDD.47 BOM+DOC (`Red47_BOM_DOC_v1.2.pdf`), Philips EF86 datasheet (`EF86_Philips.pdf`), JJ & Philips E88CC datasheets (`E88CC_JJ.pdf`, `E88CC_Philips.pdf`), Chandler REDD.47 datasheet (`Chandler_REDD47_datasheet.pdf`), Tung-Sol 6AS6 datasheet (`6AS6_TungSol.pdf`), `TheAnalogMaker/circuit-codex` (GitHub: `ef86.inc`, `ef86.yaml`, `12ax7-calibration.md`), DIYRE Wiki (`rude-tube-distortion-effect`), UralTone build guide (`S008`), **và bản lưu đầy đủ GroupDIY `topic=45502` (`rude_tube_45502_full.md`, 10 trang + 14 ảnh schematic/BOM/PCB/PSU do người dùng cung cấp)**. **Còn thiếu ngoài workspace:** các file binary gốc `sources/raw/*.pdf` (external; dữ liệu trích xuất nằm trong `evidence/` và `DECISIONS.md`) và `groupdiy.com` `topic=47485` (Cloudflare 403).
Chuẩn phần cứng: **R7** (`RUDETUBE_R7.net`, `850ee2a6`, board MAJ1). R6 (`RUDETUBE_R6.net`, `7bb426ae`) là biến thể prototype; các bảng Sound brief, Bản đồ và Gap phía trên và dưới còn mô tả R5/R6. R5 lệch bản vẽ ở C_LPF, C5, R7, T2.

## Gap

| Gap | Nghe ra? (lệnh) | Dây chuyền (bậc: nguồn → có gì) | Đang dùng | Trạng thái |
|---|---|---|---|---|
| `rude_tube_schematic` (GroupDIY `topic=45502`, `47485`) | SỬA (đã cập nhật toàn bộ trị số R5) | 1: `topic=45502` **không còn bị chặn** — người dùng đã cung cấp `rude_tube_45502_full.md` (10 trang) + 14 ảnh schematic/BOM/PCB/PSU (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, `cv-sqash-modes.jpg`, `MAJ1 V1.0 Mainboard BOM.jpg`, v.v.); `topic=47485` vẫn chưa có bản lưu ngoài | Rude Tube `R5` (`RUDETUBE_R5.net`, `771c1a40`) | **đóng cho `topic=45502`** (mở nhẹ cho `topic=47485`) |
| `6AS6_g3_dual_control` (5-pin suppressor grid `G3`) | SỬA ở chế độ P2/P3/rectification (`CVUltra_Manual.pdf` p.6–7, `ds_tungsol_6as6` p.2,4,5) | 1: `6AS6_TungSol.pdf` p.2,4,5 (external PDF) → có đầy đủ đường cong `Ib/Ic2(Vg3)` và `gm(g3)=810 µmho`; giới hạn kit: `dk.py` & `spice.py` `PENTODE` chỉ có 4 pin (`P, G2, G, K`), không có pin thứ 5 `G3` | `6AS6` 4-pin (`UNVERIFIED`, `Vg3=0V`, `curve-check` FAIL `max=63.10%` / `med=5.24%` trên 1588 điểm, grid-current diode `PROXY ISG=1e-6 NG=1.5`) cho `TR`/`P1`/`PK1..PK4` | mở (KIT LIMITATION — cần `PENTODE5` có pin `G3` trong kit để mô phỏng đúng P2/P3 octave-doubling) |
| `T2_LM` / `T1_LM` & `*_SAT` (`Sowter 3528 1:1.5` / `Edcor XS1100 4:1`) | SỬA (`spice ac` `T2_LM=80H` vs `40H` + `ear --abs-gain`: 2.305 dB @20 Hz, pha 19.8° → `SỬA`) | 1: `EMI_REDD47_Manual.pdf` & thread #45502 không ghi `Lm`/B-H lõi cho Sowter 3528 / Edcor XS1100 (`T2_DCR_P=208 Ω`, `T2_DCR_S=60 Ω` lấy từ datasheet chính hãng Edcor XS1100) | `sync_map.tsv`: `T1_LM=40H`, `T1_DCR_P=200`, `T1_DCR_S=450`, `T1_K=0.9995` (**`PROXY`**); `T2_LM=40H` (chỉ R1–R6; R7 dùng `TR_OUT_LM=15H`, dải 6–35 H), `T2_K=0.9995` (**`PROXY`**), `T2_DCR_P=208`, `T2_DCR_S=60` (**`hãng`**); **B-H core saturation chưa đo (unmeasured)** | mở |
| Dòng lưới `EF86` / `E88CC` / `6AS6` (`GG/XI/CG`) | SỬA riêng khi lái rất mạnh (`P1_OD`, Drive 0,5, +4 dBu: 6AS6 `GG` x3 / chia 3 đổi H3 +3,3 / −6,7 dB); chỗ khác không đổi | E88CC: model đo 6922EH, 4 đèn (`immler_6922eh`); EF86 và 6AS6: datasheet không có đường `Ig(Vg>0)` | E88CC: đổi từ số Immler (cùng loại, khác hãng); EF86, 6AS6: **PROXY** = 12AX7 đo thật (`dafx11_triode`); cả ba thẻ **`UNVERIFIED`** | mở (6AS6) |
| `R_L1` (DCR cuộn `L1=100 mH`) | GHI (ảnh hưởng nhỏ tới Q đỉnh cộng hưởng `PK1..PK4`) | 1: GroupDIY #45502 post #83 xác nhận `L1 = DigiKey TK4425-ND = Toko 181LY-104J` (`100 mH`, sửa lỗi in nhầm `100 uH` trên schematic), DCR max datasheet Toko `181LY-104J` = `182 Ω` | `R_L1 = 182 Ω` (datasheet Toko max, thay proxy `15 Ω` cũ) | đóng (theo max datasheet; chưa đo thực tế) |

## Block

### R2 · B1 Line I/O + Bỏ NFB + Drive/Overdrive — THEORY (netlist R2 e169eae2, từ R1)

| Ref | Cũ → mới | Pin | Lý do / nguồn |
|---|---|---|---|
| C13 | 20p → — | removed | Bỏ mạng Zobel mic-input của REDD.47 khi đổi sang line 1:1 (`diyre_rude_tube`) |
| C2 | 100u → 100u | 2: FB_K→0V | Nối thẳng tụ thoát cathode V1 xuống đất do bỏ NFB tổng (`diyre_rude_tube`) |
| C7 | 100p → — | removed | Gỡ tụ bù pha vòng NFB tổng REDD.47 (`diyre_rude_tube`: no negative feedback) |
| C8 | 220p → — | removed | Gỡ tụ bù pha vòng NFB tổng REDD.47 (`diyre_rude_tube`) |
| P_DRIVE | — → 100kA | added | Thêm chiết áp DRIVE đầu vào (`diyre_rude_tube`, `cv_ultra_manual` p.5) |
| R1 | 32k → — | removed | Bỏ mạng Zobel mic-input của REDD.47 (`diyre_rude_tube`) |
| R13 | 47k5 → — | removed | Gỡ nhánh NFB tổng REDD.47 (`diyre_rude_tube`: no NFB) |
| R14 | 10k → — | removed | Gỡ nhánh NFB tổng REDD.47 (`diyre_rude_tube`: no NFB) |
| R15A | 6k81 → — | removed | Gỡ nhánh NFB tổng REDD.47 (`diyre_rude_tube`: no NFB) |
| R15B | 121k → — | removed | Gỡ nhánh NFB tổng REDD.47 (`diyre_rude_tube`: no NFB) |
| R5 | 150 → — | removed | Gỡ điện trở hồi tiếp cathode V1 (`diyre_rude_tube`: no NFB) |
| R6 | 162 → — | removed | Gỡ điện trở tinh chỉnh NFB REDD.47 (`diyre_rude_tube`) |
| R9 | 1M6 → — | removed | Gỡ NFB cục bộ anode-lưới của REDD.47 (`diyre_rude_tube`: no NFB) |
| RTERM | 100k → 100k | 1: V1_G→T1_SEC | Giữ tải thứ cấp `100k` sau biến áp vào 1:1 (`diyre_rude_tube`) |
| R_PAD1 | — → 91k | added | Cầu phân áp `-20 dB` cho chế độ Normal vs Overdrive (`cv_ultra_manual` p.5) |
| R_PAD2 | — → 10k | added | Cầu phân áp `-20 dB` cho chế độ Normal vs Overdrive (`cv_ultra_manual` p.5) |
| S1 | SPDT → — | removed | Gỡ công tắc gain NFB 34/40/46 dB của REDD.47 |
| SW_OD | — → SPDT | added | Công tắc OVER DRIVE (LO = Normal pad -20 dB, HI = Overdrive trực tiếp) |
| T1 | 1:7 → 1:1 | S_TOP: V1_G→T1_SEC | Đổi sang biến áp line 1:1 (Edcor `10K:10K`, `diyre_rude_tube`) |
| T2 | 7:1 → 2:1 | — | Đổi sang biến áp ra 2:1 (Edcor `XS1100`, `diyre_rude_tube`) |
| VR1 | 500 → — | removed | Gỡ chiết áp fine-gain NFB REDD.47 |

- Kết quả: `ear` `results/ear_b1_io_nfb.txt` (`b1_pre_ac` +38.51 dB vs `b1_post_ac` +26.28 dB, lệch FR rộng băng 15.58 dB → `SỬA`); `audit-diff` PASS (`-30,-20,-15 dBu`, `--ppc 256`: OP max `0.0966 mV`, `dGain <= 0.001 dB`, `Max dH <= 0.070 dBc`).
- Phương án đã bỏ: giữ mức kiểm `0 dBu` ở `P_DRIVE=0.25` làm quá tải mạnh V2 khiến ngspice tran dừng (`Timestep too small` tại `v2_p`); chuyển dải kiểm sang `-30..-15 dBu` trong vùng hoạt động tuyến tính/bão hoà mềm.

### R3 · B2 Tầng méo 6AS6 (V3) + Bias 10k + TR/P1 + Output Level — THEORY (netlist R3 6af5ed79, từ R2)

| Ref | Cũ → mới | Pin | Lý do / nguồn |
|---|---|---|---|
| C4 | 22n → 22n | 1: N_C4→V1_P; 2: V2_G→V3_G_IN | Ghép tầng V1 EF86 sang lưới tầng méo V3 6AS6 (`diyre_rude_tube`) |
| C_G23 | — → 470n | added | Tụ thoát lưới màn G2 của 6AS6 cho chế độ Pentode P1 (`ds_tungsol_6as6`) |
| C_HT3 | — → 10u | added | Tụ lọc nguồn tách tầng `HT_V3` (≤145 V, giữ `Va<180V`, `Vg2<140V` theo `ds_tungsol_6as6` p.1) |
| C_INT | — → 47n | added | Tụ ghép từ anode V3 6AS6 sang chiết áp Output Level (`cv_ultra_manual` p.5) |
| C_K3 | — → 47u | added | Tụ thoát cathode V3 6AS6 |
| P_BIAS | — → 10k | added | Chiết áp BIAS 10k chỉnh dòng V3 qua vùng ngọt 0.31–0.77 mA (`cv_ultra_manual` p.5, `sos_cv_review` p.2) |
| P_OUT | — → 100kA | added | Chiết áp OUTPUT LEVEL trước tầng ra V2 E88CC (`cv_ultra_manual` p.5) |
| R10 | 1M → 1M | 1: V2_G→V3_G_IN | Điện trở thoát lưới V3 6AS6 |
| R8 | 332k → — | removed | Gỡ điện trở cộng NFB cục bộ của REDD.47 (`diyre_rude_tube`) |
| R_BLEED3 | — → 100k | added | Cầu chia nguồn `HT_V3` (290V → ≤145V) bảo vệ giới hạn áp 6AS6 (`ds_tungsol_6as6` p.1) |
| R_G23 | — → 100k | added | Điện trở cấp lưới màn G2 cho 6AS6 ở chế độ Pentode P1 (`Vg2 ≈ 74–116 V`) |
| R_G3 | — → 10k | added | Grid stopper 10k cho lưới G1 của 6AS6 |
| R_HT3 | — → 100k | added | Điện trở hạ áp `HT→HT_V3` cho tầng 6AS6 |
| R_K3 | — → 2k2 | added | Điện trở chặn dòng cực đại nối tiếp `P_BIAS` (giữ `Ik <= 0.77 mA`, `cv_ultra_manual` p.5) |
| R_P3 | — → 100k | added | Điện trở tải anode 6AS6 (`Va ≈ 58–100 V` ở `0.3–0.6 mA`) |
| SW_FUNC | — → SPDT | added | Chọn chế độ `LO=TR` (nối triode G2→P) vs `HI=P1` (pentode G2→screen feed) |
| V3 | — → 6AS6 | added | Đèn méo 6AS6 (model 4-pin `Vg3=0V` fit từ `6AS6_TungSol.pdf` p.2–3, `max Ia err 4.82%`) |

- Kết quả: Quét DC `P_BIAS=0.05..0.95` cho `Ik = 0.58→0.31 mA` (TR) và `0.77→0.37 mA` (P1) — khớp sát khuyến nghị `0.25–0.6 mA` (`cv_ultra_manual` p.5). `ear` `results/ear_b2_6as6_tr_p1.txt`: TR (`+17.75 dB`, H2 `-50.2 dBc` @-10 dBu) vs P1 (`+23.49 dB`, H2 `-29.0 dBc`, H3 `-62.6 dBc`) → `SỬA`. `audit-diff`: DC OP max `0.0418 mV` (28 node), `-30/-20 dBu` PASS (`Max dH <= 0.02 dBc`); tại `-10 dBu` H2/H3 khớp `0.01–0.02 dB` (chỉ H4 ở `-85 dBc` chưa lắng hết).
- Phương án đã bỏ: nối `G3` riêng làm 5-pin cho P2/P3 — bị giới hạn kit (`PENTODE` chỉ có 4 pin), đã ghi vào `## Gap`.

### R4 · B3 Switchable LPF (-7.5 dB) & 3-Pos FUNCTION (TR/P1/PK) — THEORY (netlist R4 c22cece7, từ R3)

| Ref | Cũ → mới | Pin | Lý do / nguồn |
|---|---|---|---|
| C_LPF | — → 1n5 | added | Tụ lọc LPF nối tiếp `R_SHELF` tạo độ suy giảm ~`-7.7 dB` ở dải cao (`diyre_rude_tube`: `-7.5 dB ~5–10 kHz`) |
| C_PK | — → 1n5 | added | Tụ thoát lưới màn G2 chọn lọc tần số cho chế độ Peak (`PK`) trên V3 6AS6 (`diyre_rude_tube`) |
| R_G2_PK | — → 100k | added | Điện trở cấp áp lưới màn riêng cho nhánh `PK` của `SW_FUNC` |
| R_PK_DMP | — → 4k7 | added | Điện trở giảm chấn nối tiếp `C_PK` tạo đỉnh nhấn mid/high ở chế độ `PK` |
| R_SHELF | — → 33k | added | Điện trở giới hạn đáy shelf `-7.5 dB` cho LPF và tránh cực stiffness công tắc–tụ trong ngspice |
| SW_FUNC | SPDT → SP3T | HI: V3_G2_FEED→V3_G2_PK; MID: —→V3_G2_FEED | Nâng cấp công tắc 3 vị trí (`LO=TR`, `MID=P1`, `HI=PK`) dùng bản vá `SWITCH MID=node` mới của kit |
| SW_LPF | — → SPDT | added | Công tắc bật/tắt LPF (`LO=OFF`, `HI=ON`) |

- Kết quả: `SW_FUNC` 3 vị trí hoạt động đầy đủ (`LO/TR +17.46 dB`, `MID/P1 +22.78 dB`, `HI/PK +15.05 dB` @1 kHz; `ear` `results/ear_b3_func_pk.txt` → `10.855 dB` → `SỬA`); LPF `ear` `results/ear_b3_lpf.txt` → `-7.690 dB @ 20 kHz` → `SỬA`; `audit-diff` PASS trên toàn mạch 3 đèn (`-30,-20 dBu`, `--ppc 256`: OP max `0.0529 mV` / 33 node, `dGain <= 0.001 dB`, `Max dH <= 0.090 dBc`).
- Phương án đã bỏ: (1) Mạch `PK` dùng cuộn cảm `L_PK=220m` gây `ngspice tran Timestep too small` tại `t=39 ns`, đổi sang RC screen-bypass thuần (`C_PK=1n5`, `R_PK_DMP=4k7`); (2) LPF không có `R_SHELF` tụt `-18.6 dB` ở 20 kHz và tạo cực stiffness 1 ps với `RSW=1mΩ`, thêm `R_SHELF=33k` vừa khớp `-7.5 dB` vừa chạy tran ổn định.
- Bằng chứng DSP (S3–S4, 2026-12-19): `evidence/superseded/audit_diff.txt` (PASS, OP max `0.0529 mV`, THD `-30/-20/-15 dBu` `dGain 0.0000 dB`, `Max dH <= 0.030 dBc`); `evidence/superseded/verify_cpp.txt` (PASS, `--os 8 --oracle-spice -20 dBu`, null `-160.49 dB`, DC `6.8e-10 V`, ngspice gain diff `0.0000 dB`, max harm diff `0.05 dB`); `evidence/superseded/os_pick.txt` (`--no-auto`, `-30,-10 dBu`, chọn `--os 2`, worst NMR `-14.5 dB @ 3308 Hz`, `+6 dBFS stable`, CPU `23.70%`); `dsp/run.py check` 5/5 PASS (12 configs `P1/TR/PK x LPF x OD`, 3 pots `P_DRIVE/P_BIAS/P_OUT`); `evidence/superseded/cpu_linux.txt` & `evidence/superseded/cpu_product.txt` (stereo `22.98–33.37% @ 48k`, `23.01–33.38% @ 96k`, `39.58–60.02% @ 192k`); `evidence/superseded/audit4b_1000.txt` (PASS `-30/-20/-10 dBu`, null `-88.9..-92.4 dB`, alias `<= -167.9 dBc`); `evidence/superseded/audit4b_5000.txt` (PASS `-30/-20/-10 dBu`, null `-64.9..-65.0 dB`, alias `<= -152.5 dBc`); negative control `--params '{"output":1}'` FAIL đúng kỳ vọng (`+0.996 dB` -> `SỬA`); VST3 build & `pluginval`: `NOT RUN` (chưa cài JUCE/pluginval trong sandbox; probe lại 2026-12-21: `evidence/probe_2026-12-21.txt`, pluginval=MISSING juce=MISSING).

### R5 · Real Hardware Rebuild (bernbrue REDD-to-CV Mod + MAJ1 V1.0) — THEORY (netlist R5 771c1a40, từ R4)

> **Ghi chú tách nhánh nguồn HT (`R7` split cho DK 4-stage):** Trên schematic/BOM gốc (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, `MAJ1 V1.0 Mainboard BOM`), `R7 = 20k || C1A=10u || C1B=100n` (node chung `HT_AB`). Trong `RUDETUBE_R5.net`, nhánh này được tách tương đương thành `R7A = 44k || C1A1=5u || C1B1=50n` (`HT_V1`, cấp V1 EF86) và `R7B = 40k || C1A2=5u || C1B2=50n` (`HT_V2`, cấp V2 6AS6) để phục vụ phân hoạch 4-stage DK (đã kiểm chứng trong NGSpice: `dưới 0.08 dB` AC delta so với nhánh chung `HT_AB`).

| Ref | Cũ → mới | Pin | Lý do / nguồn |
|---|---|---|---|
| C13 | — → 20p | added | Khôi phục mạng Zobel thứ cấp biến áp vào `C13=20p + R1=32k` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, `MAJ1 V1.0 Mainboard BOM`) |
| C1A | 10u → 10u | 1: HT_V1→HT_AB | Tụ lọc nguồn HT chung cho V1+V2 (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`; trong `RUDETUBE_R5.net` tách tương đương `C1A1=5u` + `C1A2=5u` cho 4-stage DK) |
| C1B | 100n → 100n | 1: HT_V1→HT_AB | Tụ bypass HF nguồn HT chung (`MAJ1 V1.0 Mainboard BOM`; trong `RUDETUBE_R5.net` tách `C1B1=50n` + `C1B2=50n` cho 4-stage DK) |
| C2 | 100u → 100u | 2: 0V→V1_KF | Nối tụ thoát cathode V1 qua `R5=150` xuống đất theo mạch gốc (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| C4 | 22n → 22n | 1: V1_P→SUM_NODE; 2: V3_G_IN→V3_G | Chuyển `C4=22n` sang nối `SUM_NODE` vào lưới tầng ra V3 E88CC (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, GroupDIY #45502 post #12-13) |
| C5 | 1u → 10u | 1: V2_P→V3_P | **SAI, sửa ở R6.** Bản vẽ ghi `1/350V`. `10u` chỉ để xóa đỉnh LC khi mô phỏng với `T2_LM=40H` (số đoán); đỉnh đó là của mạch thật |
| C6 | 100u → 100u | 1: V2_K→V3_K | Đánh số lại tầng ra E88CC từ `V2` → `V3`; giữ `C6=100u` bypass cathode (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| C_EF_OUT | — → 470n | added | Tụ ghép tầng từ anode V1 EF86 sang nút LPF/Overdrive (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, `MAJ1 V1.0 Mainboard BOM`) |
| C_G23 | 470n → — | removed | Thay bằng `C_G2_2=220n` theo schematic/BOM thật (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, `MAJ1 V1.0 Mainboard BOM`) |
| C_G2_2 | — → 220n | added | Tụ thoát lưới màn G2 cho V2 6AS6 chế độ Pentode (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, `MAJ1 V1.0 Mainboard BOM`) |
| C_HT3 | 10u → — | removed | Gỡ cầu chia nguồn `HT_V3` tự tạo ở R3/R4; R5 cấp V2 từ `R7=20k || 10u` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, post #176) |
| C_INT | 47n → 470n | 1: V3_P→V2_P | Đổi giá trị tụ ghép tầng V2 6AS6 → `P_OUT` sang `470n` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, `MAJ1 V1.0 Mainboard BOM`) |
| C_K10 | — → 10u | added | Tụ thoát cathode `10u` cho chế độ `TR`/`P1` trên công tắc 2x6 (`cv-sqash-modes.jpg`, `b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| C_K3 | 47u → — | removed | Thay bằng `C_K10=10u` + nhánh `C_PK1..4` theo công tắc 2x6 (`cv-sqash-modes.jpg`, `MAJ1 V1.0 Mainboard BOM`) |
| C_LPF | 1n5 → 680p | 1: OUT_POT_TOP→LPF_NODE; 2: LPF_RC→LPF_SW | **SAI, sửa ở R6.** Bản vẽ ghi `0,22 uF`; `68n` là gợi ý của người thiết kế cho ai thấy cắt quá nhiều. `680p` được chỉnh theo `-7.5 dB` của sản phẩm khác (DIYRE), không phải sửa lỗi in 100x |
| C_PK | 1n5 → — | removed | Gỡ RC screen-bypass giả định ở R4; thay bằng mạng LC cathode `C_PK1..4 + L1` (`cv-sqash-modes.jpg`, post #83) |
| C_PK1 | — → 680n | added | Tụ cộng hưởng Peak bậc 1 trên công tắc 2x6 (`cv-sqash-modes.jpg`, `MAJ1 V1.0 Mainboard BOM`) |
| C_PK2 | — → 470n | added | Tụ cộng hưởng Peak bậc 2 trên công tắc 2x6 (`cv-sqash-modes.jpg`, `MAJ1 V1.0 Mainboard BOM`) |
| C_PK3 | — → 220n | added | Tụ cộng hưởng Peak bậc 3 trên công tắc 2x6 (`cv-sqash-modes.jpg`, `MAJ1 V1.0 Mainboard BOM`) |
| C_PK4 | — → 100n | added | Tụ cộng hưởng Peak bậc 4 trên công tắc 2x6 (`cv-sqash-modes.jpg`, `MAJ1 V1.0 Mainboard BOM`) |
| L1 | — → 100m | added | Cuộn cảm Peak `L1 = 100 mH` (`DigiKey TK4425-ND = Toko 181LY-104J`, GroupDIY #45502 post #83), sửa lỗi in nhầm `100 uH` trên schematic (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| P_BIAS | 10k → 10kA | 1: V3_K_MID→V2_K | Biến trở Bias `10kA` nối từ cathode V2 xuống đất song song `R_MTR=2k5` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, GroupDIY #45502 post #127) |
| P_DRIVE | 100kA → 1MA | W: V1_G→V2_G_IN | Chuyển chiết áp `DRIVE` `1MA` về trước lưới V2 6AS6 sau `SW_OD` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, `MAJ1 V1.0 Mainboard BOM`) |
| P_OUT | 100kA → 50kA | W: V2_G→OUT_POT_W | Giảm chiết áp `OUTPUT` từ `100kA` xuống `50kA` (`GroupDIY #45502`, bernbrue 18/11/2011: "changed the output pot ... to 50K"; ảnh `b9fbd1c9` vẫn ghi `100K`) |
| R1 | — → 32k | added | Khôi phục điện trở Zobel thứ cấp biến áp vào cùng `C13=20p` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, `MAJ1 V1.0 Mainboard BOM`) |
| R10 | 1M → 1M | 1: V3_G_IN→V3_G | Chuyển `R10=1M` sang điện trở thoát lưới tầng ra V3 E88CC (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| R11 | 8k25 → 8k25 | 2: V2_P→V3_P | Đánh số lại tầng ra E88CC từ `V2` → `V3`; giữ `R11=8k25` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| R12 | 200 → 200 | 1: V2_K→V3_K | Đánh số lại tầng ra E88CC từ `V2` → `V3`; giữ `R12=200` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| R2 | 100k → 100k | 1: HT_V1→HT_AB | Tải anode V1 EF86 nối nguồn decoupling `HT_AB` (tách `HT_V1` trong `RUDETUBE_R5.net`) (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| R25 | 1k → 1k | 1: V2_G→V3_G; 2: V2A_G→V3A_G | Đánh số lại grid stopper nửa A đèn E88CC sang `V3A` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| R26 | 1k → 1k | 1: V2_G→V3_G; 2: V2B_G→V3B_G | Đánh số lại grid stopper nửa B đèn E88CC sang `V3B` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| R3 | 392k → 392k | 1: HT_V1→HT_AB | Điện trở lưới màn G2 V1 EF86 nối nguồn decoupling `HT_AB` (tách `HT_V1` trong `RUDETUBE_R5.net`) (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| R4 | 1k → 2k8 | — | Đổi điện trở cathode V1 EF86 sang `2k8` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, `MAJ1 V1.0 Mainboard BOM`) |
| R5 | — → 150 | added | Khôi phục điện trở nối tiếp `C2=100u` ở cathode V1 (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, `MAJ1 V1.0 Mainboard BOM`) |
| R7 | 51k1 → 20k | 2: HT_V1→HT_AB | Hạ `R7` xuống `20k` từ `HT=290V` (`GroupDIY #45502 post #176`, `b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`); trong `RUDETUBE_R5.net` tách `R7A=44k` + `R7B=40k` cho 4-stage DK (`dưới 0.08 dB` AC delta) |
| R8 | — → 330k | added | Khôi phục nhánh hồi tiếp đảo pha `R8=330k` từ `P_OUT` về `SUM_NODE` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, `MAJ1 V1.0 Mainboard BOM`) |
| R9 | — → 1M6 | added | Khôi phục điện trở hồi tiếp cục bộ `R9=1M6` từ anode V3 E88CC về `SUM_NODE` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, GroupDIY #45502 post #12-13) |
| R_BLEED3 | 100k → — | removed | Gỡ cầu chia nguồn `HT_V3` giả định ở R3/R4 (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, post #176) |
| R_G1 | — → 1M | added | Điện trở thoát lưới `1M` cho V1 EF86 (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, `MAJ1 V1.0 Mainboard BOM`) |
| R_G23 | 100k → — | removed | Thay bằng `R_G2_2=330k` cho lưới màn G2 V2 6AS6 (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| R_G2IN | — → 1M | added | Điện trở thoát lưới `1M` tại đầu vào `P_DRIVE` wiper (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| R_G2S | — → 1k | added | Grid stopper `1k` trước lưới G1 của V2 6AS6 (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, `MAJ1 V1.0 Mainboard BOM`) |
| R_G2_2 | — → 330k | added | Điện trở cấp lưới màn G2 cho V2 6AS6 (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, `MAJ1 V1.0 Mainboard BOM`) |
| R_G2_PK | 100k → — | removed | Gỡ nhánh cấp G2 riêng của Peak R4 (`cv-sqash-modes.jpg`) |
| R_G3 | 10k → — | removed | Thay bằng `R_G2S=1k` theo schematic thật (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| R_HT3 | 100k → — | removed | Gỡ điện trở hạ áp `HT_V3` giả định ở R3/R4 (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, post #176) |
| R_IN1 | — → 2k2 | added | Nhánh nối tiếp phía HOT của Line Input Pad `2k2/220R/2k2` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, GroupDIY #45502 post #8) |
| R_IN2 | — → 2k2 | added | Nhánh nối tiếp phía COLD của Line Input Pad `2k2/220R/2k2` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, GroupDIY #45502 post #8) |
| R_INSH | — → 220 | added | Điện trở shunt `220 Ω` của Line Input Pad cân bằng (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, GroupDIY #45502 post #8) |
| R_K3 | 2k2 → — | removed | Thay bằng `P_BIAS=10kA || R_MTR=2k5` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, post #127) |
| R_L1 | — → 182 | added | Điện trở DCR nối tiếp cuộn `L1=100 mH`: `182 Ω` = DCR max datasheet Toko `181LY-104J` (`ds_toko_10rb`, R5v2 bên dưới; thay proxy `15 Ω` cũ) (`DigiKey TK4425-ND`, post #83) |
| R_MTR | — → 2k5 | added | Điện trở shunt đồng hồ đo dòng Bias `2k5` song song `P_BIAS` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, GroupDIY #45502 post #127) |
| R_OD1 | — → 330k | added | Bậc 1 cầu phân áp Overdrive 3 mức (`3x330k`, `b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, `MAJ1 V1.0 Mainboard BOM`) |
| R_OD2 | — → 330k | added | Bậc 2 cầu phân áp Overdrive 3 mức (`3x330k`, `b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, `MAJ1 V1.0 Mainboard BOM`) |
| R_OD3 | — → 330k | added | Bậc 3 cầu phân áp Overdrive 3 mức (`3x330k`, `b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, `MAJ1 V1.0 Mainboard BOM`) |
| R_OUTSH | — → 100k | added | Điện trở thoát DC sơ cấp biến áp ra `T2` sau `C5=10u` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| R_P2 | — → 100k | added | Điện trở tải anode V2 6AS6 (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, `MAJ1 V1.0 Mainboard BOM`) |
| R_P3 | 100k → — | removed | Đổi tên ref theo tầng `V3→V2` thành `R_P2=100k` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| R_PAD1 | 91k → — | removed | Thay bằng cầu Overdrive 3 mức `R_OD1..3 = 3x330k` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| R_PAD2 | 10k → — | removed | Thay bằng cầu Overdrive 3 mức `R_OD1..3 = 3x330k` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| R_PK_DMP | 4k7 → — | removed | Gỡ điện trở giảm chấn Peak RC giả định ở R4; thay bằng `L1=100 mH + R_L1=182 Ω` (`cv-sqash-modes.jpg`, post #83) |
| R_SHELF | 33k → — | removed | Gỡ điện trở shelf LPF giả định ở R4; LPF thật chỉ dùng tụ `C_LPF` (bản vẽ `0,22 uF`; R5 dùng nhầm `680p`) |
| SW_FUNC | SP3T → — | removed | Tách thành tổ hợp công tắc `SW_MODE + SW_KSRC + SW_PKA + SW_PKB` mô phỏng 2x6 `TR/P1/PK1..PK4` (`cv-sqash-modes.jpg`) |
| SW_KSRC | — → SPDT | added | Chọn nhánh cathode V2 `LO=C_K10 (TR/P1)` vs `HI=Peak LC (PK1..PK4)` (`cv-sqash-modes.jpg`) |
| SW_MODE | — → SPDT | added | Chọn lưới màn G2 V2 `LO=V2_P (Triode)` vs `HI=V2_G2_FEED (Pentode/Peak)` (`cv-sqash-modes.jpg`) |
| SW_OD | SPDT → SP3T | HI: T1_SEC→LPF_NODE; LO: PAD_OUT→OD_MID2; MID: —→OD_MID1 | Nâng công tắc Overdrive sang 3 vị trí (`LO=OD_MID2`, `MID=OD_MID1`, `HI=LPF_NODE`) (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| SW_PKA | — → SP3T | added | Chọn `C_PK1 (680n)` / `C_PK2 (470n)` / chuyển tiếp sang `SW_PKB` (`cv-sqash-modes.jpg`) |
| SW_PKB | — → SPDT | added | Chọn `C_PK3 (220n)` / `C_PK4 (100n)` cho dải Peak (`cv-sqash-modes.jpg`) |
| T1 | 1:1 → 1:1.5 | P_BOTTOM: IN_COLD→T1_P_BOT; P_TOP: IN_HOT→T1_P_TOP | Đổi sang biến áp vào `Sowter 3528 (1:1.5)` sau pad `2k2/220R/2k2` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`, GroupDIY #45502 post #71); thông số `sync_map.tsv` là `PROXY`, B-H core unmeasured |
| T2 | 2:1 → 4:1 | — | Đổi sang biến áp ra `Edcor XS1100` nối lại `4:1` (`GroupDIY #45502 post #78`); thông số `sync_map.tsv` là `PROXY`, B-H core unmeasured |
| V1 | EF86 → EF86 | G: V1_G→T1_SEC | Nối thẳng thứ cấp `T1` vào lưới V1 EF86 (qua `RTERM=100k`, `R_G1=1M`, Zobel `C13/R1`) (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| V2 | — → 6AS6 | added | Đặt tầng méo 6AS6 đúng vị trí `V2` (giữa EF86 và E88CC; model 4-pin `UNVERIFIED`, thiếu `g3`, grid-current `PROXY ISG=1e-6 NG=1.5`) (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| V2A | E88CC → — | removed | Đánh số lại nửa A đèn E88CC từ `V2A` → `V3A` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| V2B | E88CC → — | removed | Đánh số lại nửa B đèn E88CC từ `V2B` → `V3B` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| V3 | 6AS6 → — | removed | Đánh số lại tầng méo 6AS6 từ `V3` → `V2` (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| V3A | — → E88CC | added | Đánh số lại nửa A tầng ra E88CC sang `V3A` (model `UNVERIFIED`, max 8.06% / med 3.04%, grid-current `PROXY ISG=1e-6 NG=1.5`) (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |
| V3B | — → E88CC | added | Đánh số lại nửa B tầng ra E88CC sang `V3B` (song song `V3A`) (`b9fbd1c9-ccfa-492a-a465-301fc46049fc.jpg`) |

- Kết quả: R5 đã dựng khớp toàn bộ topology và trị số linh kiện chính từ archive GroupDIY `topic=45502` (`rude_tube_45502_full.md` + 14 ảnh schematic/BOM/PCB/PSU). Đã kiểm chứng tách nhánh nguồn `R7=20k || 10u` → `R7A=44k || 5u` (V1) & `R7B=40k || 5u` (V2) trong NGSpice đạt `dưới 0.08 dB` AC delta so với nhánh chung `HT_AB`. Quá trình build/audit DSP cho R5 đang được thực hiện riêng trong `dsp/source/*`.
- Phương án đã bỏ: (1) Giữ trị số in nhầm `L1 = 100 uH` từ schematic gốc — đã sửa thành `100 mH` (`DigiKey TK4425-ND = Toko 181LY-104J`, post #83); (2) Giữ cấu trúc R4 tự suy diễn (`Edcor 1:1 / 2:1`, `R_SHELF=33k`, `R_PK_DMP=4k7`, `C_PK=1n5`, không NFB `R8/R9`) — đã thay toàn bộ bằng trị số mạch thật R5.
- Bằng chứng RG regeneration 2026-12-21 (netlist `771c1a40`, runtime `dsp/source/gmk_dk_runtime.h` `37340a63`, `--cut T1_SEC,V1_P --cut-load on --os 4 --os-max 4`, không `--table`; giữ trạng thái `THEORY`, KHÔNG ACCEPT, không hạ ngưỡng vì `evidence/superseded/cpu_product.txt` >= 95%):
  - `evidence/superseded/audit4b_r5_1k.txt`, `evidence/superseded/audit4b_r5_5k.txt` (`audit-4b`, `-10/4/14 dBu`, 1 kHz và 5 kHz, `rc=0`, 0 `SỬA`/FAIL): 1 kHz null `-111.9/-104.3/-93.9 dB` (gain `-0.004 dB`, pha `-0.00°`, alias `-161.8/-153.2/-134.1 dBc`); 5 kHz null `-82.4/-82.4/-81.8 dB` (gain `+0.000/-0.000 dB`, pha `-0.00°`, alias `-149.7/-154.6/-96.5 dBc`, `BỎ QUA`).
  - `evidence/superseded/verify_cpp_r5_p4dBu.txt` (`dk verify-cpp --oracle-spice --os 4 --level 4`, 9 cấu hình, `rc=0`): **9/9 PASS** — `TR -85.04`, `P1 -87.76`, `PK1 -84.97`, `PK2 -84.97`, `PK3 -84.97`, `PK4 -84.97`, `TR_OD -86.53`, `P1_OD -83.31`, `TR_LPF -83.32 dB` (mọi `null@1k/5k/15k <= -83.31 dB`, `dc <= 3.1e-05 V`); oracle ngspice PASS (`gain +13.337 vs +13.337 dB`, diff `0.0003 dB`, max harm diff `0.16 dB`, max residual `-100.7 dBc`). Bản cũ `-20 dBu` đã chuyển sang thư mục `evidence/superseded/`.
  - `evidence/superseded/cpu_product.txt` (`os-pick --cpu-only --dsp dsp`): **CPU FAIL thật (>= 95%)** — stereo 1 kHz `0.05/0.50/2.00 FS` = `77.93/96.34/96.69% @ 48k`, `78.52/96.85/97.21% @ 96k`, `80.98/99.33/99.50% @ 192k`; 15 kHz `0.50 FS` = `187.28% @ 48k`, `188.35% @ 96k`, `190.56% @ 192k` (máy Linux chia sẻ, giải nội bộ 192 kHz không `--table`).
  - `evidence/superseded/pluginval_r5_s10.txt` (Linux Release VST3, JUCE `/tmp/juce`, `CTest 3/3 PASSED`, `pluginval v1.0.4 --strictness-level 10 --validate-in-process --skip-gui-tests`): **SUCCESS (`rc=0`)**.
  - `evidence/superseded/os_pick_r5.txt` (`os-pick`, `--no-auto`, `4,14 dBu`, cầu monolithic không `--table`): `2x` worst NMR `+11.9 dB` FAIL, công cụ chọn `--os 4`; bản RG hiện tại dùng `kOs=4, kOsMax=4`.
  - Model: `E88CC` `evidence/curve_E88CC.txt` curve-check PASS (max `8.06%`, med `3.04%`); `EF86` `evidence/curve_EF86.txt` FAIL max `52.12%` (med `2.60%`, 40/216 điểm trên 10%, tệ nhất gần cutoff `Vg1=-3.5 V`) và `6AS6` `evidence/curve_6AS6.txt` FAIL max `63.10%` (med `5.24%`, 418/1588 điểm trên 10%, bỏ 845 hàng `Vg3` khác 0) — vẫn `UNVERIFIED`, `BỎ QUA` cho tới khi fit lại đường cong cutoff.

### R6 · Biến thể prototype theo sơ đồ "REDD to CV Mod" — THEORY (netlist R6 7bb426ae, từ R5)

| Ref | Cũ → mới | Pin | Lý do / nguồn |
|---|---|---|---|
| C_LPF | 680p → 220n | — | Bản vẽ "REDD to CV Mod": `0,22 uF`; MAJ1 C7 cũng `.22uF` |
| C5 | 10u → 1u | — | Bản vẽ `C5 1//350V`; MAJ1 C15 `1uF/350V` |
| R7 | — → 20k | added | Bản vẽ: một R7 `20K` nuôi chung V1 và V2 |
| C1A | — → 10u | added | Bản vẽ `10/450V` |
| C1B | — → 100n | added | Bản vẽ `.1/450V` |
| R7A | 44k → — | removed | Chia nhánh để tính DK, không có trên phần cứng |
| R7B | 40k → — | removed | như R7A |
| C1A1 | 5u → — | removed | như R7A |
| C1A2 | 5u → — | removed | như R7A |
| C1B1 | 50n → — | removed | như R7A |
| C1B2 | 50n → — | removed | như R7A |
| R2 | 100k → 100k | 1: HT_V1→HT_AB | Nút nguồn chung |
| R3 | 392k → 392k | 1: HT_V1→HT_AB | Nút nguồn chung |
| R_P2 | 100k → 100k | 1: HT_V2→HT_AB | Nút nguồn chung |
| R_G2_2 | 330k → 330k | 1: HT_V2→HT_AB | Nút nguồn chung |
| P_DRIVE | 1MA → 1M | — | Bản vẽ `1M`, BOM MAJ1 `Linear 1M`; pot log là mod của một người ráp (thread 45502) |
| T2 | 4:1 → 4:1 | S_BOTTOM: OUT_HOT→OUT_COLD; S_TOP: OUT_COLD→OUT_HOT | R5 đảo cuộn để ra cùng pha, không có nguồn; bản vẽ không ghi cực tính. Nay để như vẽ, ngõ ra đảo pha |

Bản vẽ: `REDD2CULTUREVULTURE MOD.pdf` (rõ) và `b9fbd1c9-….png` (scan cùng tờ, mờ). Khung tên: "REDD to CV Mod", A4, sheet 1 of 1, ô Rev để trống.

**Mọi chỗ R6 còn khác bản vẽ** (các linh kiện khác đã đối chiếu và đúng trị số):

| Linh kiện | Bản vẽ | R6 | Lý do, nguồn |
|---|---|---|---|
| P_OUT | 100K | 50kA | bernbrue 18/11/2011: "changed the output pot … to 50K. Schematic updated"; tờ ta có là bản trước đó. Độ cong log: BOM MAJ1 `Log 22K` |
| L1 | 100 uH | 100 mH | Người thiết kế dùng `TK4425-ND` (100 mH). Tần số ghi trên bản vẽ (400/550/1100/1600 Hz với 0,68/0,47/0,22/0,1 uF) đòi 95…233 mH; 100 uH cho 19…50 kHz. BOM MAJ1 vẫn ghi 100 uH |
| R_L1 | không vẽ | 182 | DCR max của cuộn, datasheet Toko |
| R8 | 332K (hình trên), 330K (hình dưới) | 330k | Bản vẽ tự lệch 0,6 % |
| Đồng hồ 1 mA | nối tiếp 2K5 | bỏ nội trở | Chưa có số; làm R nhánh nhỏ hơn thật |
| Jack DI | có | bỏ | Chỉ mô phỏng ngõ line |
| G3 của V2 | nối cathode | thẻ 4 chân, Vg3=0 | Tương đương. Chỉ thiếu nếu làm mod P2/P3/CV: G3 −3 V làm gm1 giảm 4,8 dB, Ia giảm 31 % (RCA/Tung-Sol 120/120/−2 V) |

Biến thể đã biết, KHÔNG phải mặc định: `C_LPF` 0,1 uF / 68 nF (bernbrue 29/4/2013), 330 pF (`baadc0de`, thread 49623). Board MAJ1 là mạch khác bản vẽ này: EF86 200K/1M, chia 470K/470K/70K, HT 6K8, pot ra 22K log, 50K + 9K1 (PAD), 4M7.

- Kết quả (`evidence/r6_response_2026-12-23.txt`; dB so với 1 kHz khi tắt LPF, cùng thẻ đèn):
  - LPF bật, TR: 1 kHz R5 −0,6, R6 −41,6 (68n: −31,4); 10 kHz −11,7 → −61,6. Tức là mất gần hết tín hiệu. Khớp hướng với hai người ráp ("too much hi cut", "still too strong"), nhưng chưa ai đo dB.
  - LPF tắt, TR, đỉnh trầm: R5 +2,2 dB @11 Hz; R6 +12,0 dB @27 Hz (`T2_LM` 40 H), +12,8 @34 Hz (24 H), +12,6 @53 Hz (10 H). P1: +3,4 / +5,4 / +7,4 dB.
  - Đồ thị RMAA của người thiết kế (`rude-tube-freq-resp.jpg`; chưa rõ chế độ): khoảng +4 dB @20 Hz, +1,5 @30 Hz, +0,8 @50 Hz. Đỉnh trầm có thật nhưng thấp hơn model: thiếu tổn hao lõi và `T2_LM` là số đoán.
  - ngspice hội tụ ở cả 6 cấu hình R6, không đổi trị số nào.
- Phương án đã bỏ: giữ 680p, 10u, R7 chia đôi, đảo cuộn T2 (đều không có nguồn phần cứng).
- DSP không sinh từ R6; bản hiện hành sinh từ R7 (cuối khối R7).

### R7 · Chuẩn phần cứng: board sản xuất MAJ1 V1.0 — THEORY (netlist R7 850ee2a6, từ R6)

| Ref | Cũ → mới | Pin | Lý do / nguồn |
|---|---|---|---|
| C1 | — → 20p | added | Bản vẽ MAJ1, chép 1:1 |
| C10 | — → 10u | added | Bản vẽ MAJ1, chép 1:1 |
| C11 | — → 680n | added | Bản vẽ MAJ1, chép 1:1 |
| C12 | — → 470n | added | Bản vẽ MAJ1, chép 1:1 |
| C13 | 20p → 220n | 1: T1_SEC→SWB_6; 2: ZOB_MID→L1_TOP | Bản vẽ MAJ1, chép 1:1 |
| C14 | — → 100n | added | Bản vẽ MAJ1, chép 1:1 |
| C15 | — → 1u | added | Bản vẽ MAJ1, chép 1:1 |
| C16 | — → 10u | added | Bản vẽ MAJ1, chép 1:1 |
| C17 | — → 100n | added | Bản vẽ MAJ1, chép 1:1 |
| C18 | — → 22n | added | Bản vẽ MAJ1, chép 1:1 |
| C19 | — → 100u | added | Bản vẽ MAJ1, chép 1:1 |
| C1A | 10u → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| C1B | 100n → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| C2 | 100u → 10u | 1: V1_K→HT_AB; 2: V1_KF→0V | Bản vẽ MAJ1, chép 1:1 |
| C3 | 470n → 100n | 1: V1_G2→HT_AB | Bản vẽ MAJ1, chép 1:1 |
| C4 | 22n → 100u | 1: SUM_NODE→V1_K; 2: V3_G→C4_R5 | Bản vẽ MAJ1, chép 1:1 |
| C5 | 1u → 470n | 1: V3_P→V1_G2; 2: T2_P→0V | Bản vẽ MAJ1, chép 1:1 |
| C6 | 100u → 470n | 1: V3_K→V1_P; 2: 0V→LPF_1 | Bản vẽ MAJ1, chép 1:1 |
| C7 | — → 220n | added | Bản vẽ MAJ1, chép 1:1 |
| C8 | — → 470n | added | Bản vẽ MAJ1, chép 1:1 |
| C9 | — → 220n | added | Bản vẽ MAJ1, chép 1:1 |
| C9A | 10u → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| C9B | 100n → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| C_EF_OUT | 470n → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| C_G2_2 | 220n → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| C_INT | 470n → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| C_K10 | 10u → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| C_LPF | 220n → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| C_PK1 | 680n → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| C_PK2 | 470n → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| C_PK3 | 220n → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| C_PK4 | 100n → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| J1 | IO → IO | 1: IN_HOT→XLR_IN_2; 2: IN_COLD→XLR_IN_3; 3: OUT_HOT→XLR_OUT_2; 4: OUT_COLD→XLR_OUT_3; 6: HT→BPLUS; 7: —→DI_TIP | Bản vẽ MAJ1, chép 1:1 |
| K1P1 | — → SPDT | added | Bản vẽ MAJ1, chép 1:1 |
| K1P2 | — → SPDT | added | Bản vẽ MAJ1, chép 1:1 |
| K2P1 | — → SPDT | added | Bản vẽ MAJ1, chép 1:1 |
| K2P2 | — → SPDT | added | Bản vẽ MAJ1, chép 1:1 |
| L1 | 100m → 100u | 1: PK_L_TOP→L1_TOP; 2: PK_L_DCR→0V | Bản vẽ, hai BOM, linh kiện thật SFAPI-101K-UL; xem dưới |
| P_BIAS | 10kA → 10kA | 1: V2_K→SWB_1 | Bản vẽ MAJ1, chép 1:1 |
| P_DRIVE | 1M → 1M | HI: DRV_TOP→DRIVE_1; W: V2_G_IN→DRIVE_3 | Bản vẽ MAJ1, chép 1:1 |
| P_OUT | 50kA → 22kA | HI: OUT_POT_TOP→OUTPUT_2; W: OUT_POT_W→OUTPUT_1 | BOM MAJ1 `Log 22K` |
| R1 | 32k → 100k | 1: ZOB_MID→TRFIN_OUT_1 | Bản vẽ MAJ1, chép 1:1 |
| R10 | 1M → 70k | 1: V3_G→OVERDRIVE_3 | Bản vẽ MAJ1, chép 1:1 |
| R11 | 8k25 → 1M | 1: HT→DRIVE_3; 2: V3_P→0V | Bản vẽ MAJ1, chép 1:1 |
| R12 | 200 → 1k | 1: V3_K→DRIVE_3; 2: 0V→V6AS6_G | Bản vẽ MAJ1, chép 1:1 |
| R13 | — → 100k | added | Bản vẽ MAJ1, chép 1:1 |
| R14 | — → 4M7 | added | Bản vẽ MAJ1, chép 1:1 |
| R15 | — → 330k | added | Bản vẽ MAJ1, chép 1:1 |
| R16 | — → 470k | added | Bản vẽ MAJ1, chép 1:1 |
| R17 | — → 50k | added | Bản vẽ MAJ1, chép 1:1 |
| R18 | — → 330k | added | Bản vẽ MAJ1, chép 1:1 |
| R19 | — → 9k1 | added | Bản vẽ để trống trị số; BOM MAJ1 `9k1`, thread 49623 #7 "9,1K" |
| R2 | 100k → 32k | 1: HT_AB→C1_R2; 2: V1_P→0V | Bản vẽ MAJ1, chép 1:1 |
| R22 | — → 6k8 | added | Bản vẽ MAJ1, chép 1:1 |
| R23 | — → 1M | added | Bản vẽ MAJ1, chép 1:1 |
| R24 | — → 1k | added | Bản vẽ MAJ1, chép 1:1 |
| R25 | 1k → 1M6 | 1: V3_G→NFB; 2: V3A_G→V2_P | Bản vẽ MAJ1, chép 1:1 |
| R26 | 1k → 200 | 1: V3_G→V2_K; 2: V3B_G→0V | Bản vẽ MAJ1, chép 1:1 |
| R27 | — → 8k25 | added | Bản vẽ MAJ1, chép 1:1 |
| R28 | — → 100k | added | Bản vẽ MAJ1, chép 1:1 |
| R29 | — → 1k | added | Bản vẽ MAJ1, chép 1:1 |
| R3 | 392k → 1M | 1: HT_AB→DI_3; 2: V1_G2→0V | Bản vẽ MAJ1, chép 1:1 |
| R5 | 150 → 150 | 1: V1_KF→C4_R5 | Bản vẽ MAJ1, chép 1:1 |
| R6 | — → 200k | added | Bản vẽ MAJ1, chép 1:1 |
| R7 | 20k → 1M | 1: HT→HT_AB; 2: HT_AB→V1_G2 | Bản vẽ MAJ1, chép 1:1 |
| R8 | 330k → 470k | 1: OUT_POT_W→LPF_1; 2: SUM_NODE→OVERDRIVE_2 | Bản vẽ MAJ1, chép 1:1 |
| R9 | 1M6 → 470k | 1: V3_P→OVERDRIVE_2; 2: SUM_NODE→OVERDRIVE_3 | Bản vẽ MAJ1, chép 1:1 |
| RTERM | 100k → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| R_G1 | 1M → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| R_G2IN | 1M → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| R_G2S | 1k → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| R_G2_2 | 330k → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| R_IN1 | 2k2 → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| R_IN2 | 2k2 → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| R_INSH | 220 → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| R_L1 | 182 → — | removed | DCR của cuộn 100 mH; cuộn 100 uH khoảng 0,2 Ω, bỏ qua |
| R_METER | — → 200 | added | Điện trở trong của đồng hồ, không có trên bản vẽ: PROXY 200 Ω |
| R_MTR | 2k5 → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| R_OD1 | 330k → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| R_OD2 | 330k → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| R_OD3 | 330k → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| R_OUTSH | 100k → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| R_P2 | 100k → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| SWA | — → SPDT | added | Bản vẽ MAJ1, chép 1:1 |
| SWB1 | — → SP3T | added | Bản vẽ MAJ1, chép 1:1 |
| SWB2 | — → SP3T | added | Bản vẽ MAJ1, chép 1:1 |
| SW_DI | — → SPDT | added | Bản vẽ MAJ1, chép 1:1 |
| SW_KSRC | SPDT → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| SW_LPF | SPDT → SPST | C: LPF_SW→LPF_1; HI: 0V→LPF_2 | Bản vẽ MAJ1, chép 1:1 |
| SW_MODE | SPDT → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| SW_OD | SP3T → SP3T | C: DRV_TOP→DRIVE_1; HI: LPF_NODE→LPF_1; LO: OD_MID2→OVERDRIVE_3; MID: OD_MID1→OVERDRIVE_2 | Bản vẽ MAJ1, chép 1:1 |
| SW_PAD | — → SPST | added | Bản vẽ MAJ1, chép 1:1 |
| SW_PKA | SP3T → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| SW_PKB | SPDT → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| SW_SQUISH | — → SPST | added | Bản vẽ MAJ1, chép 1:1 |
| T1 | 1:1.5 → — | removed | R7 dùng TR_IN |
| T2 | 4:1 → — | removed | R7 dùng TR_OUT |
| TRIM1 | — → 5k@3k | added | Bản vẽ 5K; nấc 3k = 1 mA toàn thang ở Bias max (cách chỉnh của người thiết kế, 10/5/2013), tính bằng thẻ tạm |
| TR_IN | — → 1:1 | added | Edcor WSM10K/10K, thread 49623 #40, #137, #138 |
| TR_OUT | — → 2:1 | added | Edcor XS1100, `xs1100_wiring` + `edcor_xs1100_spec`; xem dưới |
| V1 | EF86 → EF86 | G: T1_SEC→DI_3 | Bản vẽ MAJ1, chép 1:1 |
| V2 | 6AS6 → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| V2A | — → E88CC | added | Bản vẽ MAJ1, chép 1:1 |
| V2B | — → E88CC | added | Bản vẽ MAJ1, chép 1:1 |
| V3A | E88CC → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| V3B | E88CC → — | removed | Không có trên bản vẽ MAJ1, hoặc mang tên khác |
| V6AS6 | — → 6AS6 | added | Bản vẽ MAJ1, chép 1:1 |

Bản vẽ: `maj1_schematic`. Đổi tên và nối dây nhiều vì R7 chép lại từ đầu theo tên linh kiện trên bản vẽ; R6 giữ làm biến thể prototype (sơ đồ "REDD to CV Mod").
Người thiết kế: "build it strictly to the schematic" (thread 49623 #218).

**Đọc hai lần** (`evidence/r7_second_reading_2026-12-23.txt`): cùng một agent đọc lại từ ảnh cắt mới sau khi R7 đã lưu, không phải người thứ hai. netgen-lvs: 68 linh kiện, 52 nút ở cả hai bên, khớp duy nhất; 3 lỗi cố ý đều bị bắt.

**Chỗ tài liệu mâu thuẫn.** Bản vẽ thắng. BOM MAJ1 (8/2012) cùng đợt phát hành với bản vẽ, không phải thay đổi thiết kế về sau; `maj1_bom_2025` là bản chép lại của một người ráp.

| Linh kiện | Bản vẽ | BOM MAJ1 | BOM 2025 | R7 | Lý do |
|---|---|---|---|---|---|
| C1 | 20p | 22p | 22p | 20p | Bỏ hẳn C1-R2 chỉ đổi 0,1 dB @20 kHz |
| C11 | 680n | 680n | 68n | 680n | Hai nguồn gốc khớp nhau. 68n biến PK1 thành gần PK4 |
| C19 | 100u | 10u | 100u | 100u | bernbrue #23: "100 uF/6V is correct!" 10u: −4,3 dB @50 Hz |
| R19 | trống | 9k1 | 9k1 | 9k1 | Nguồn duy nhất, thread #7 xác nhận |
| C10 của PSU | 100n | 100n | 470n | — | Không nằm trong netlist |
| L1 | 100 uH | 100 uH | 100 uH | 100 uH | Xem dưới |

- **L1 = 100 uH.** Bản vẽ, hai BOM, mã linh kiện, và chính người thiết kế (23/8/2012) chỉ cho người ráp PCB cuộn 100 uH. `TK4425-ND` 100 mH là prototype 9/2011. Với 100 uH, PK1..PK4 KHÔNG có đỉnh mid, chỉ là kệ cao: PK1 −8,7 dB @100 Hz, +1,6 @10 kHz; PK4 +8,7 @5 kHz. Với 100 mH: PK1 đỉnh khoảng 630 Hz, PK4 khoảng 1,6 kHz, gain 1 kHz −2,9 / +2,8 dB. Tần số 400…1600 Hz ghi trên sơ đồ prototype chỉ đúng với 100 mH: chủ project nên biết máy ráp đúng bản vẽ khác ý đồ ban đầu.
- **Biến áp ra = 1:1, không phải 4:1.** `xs1100_wiring` (người thiết kế đăng, #165 "wire it like in my diagram"): hai cuộn sơ cấp song song (1-5, 2-4), hai cuộn thứ cấp nối tiếp (8-9), ra 7 và 10. Bản hãng ghi cách nối này là "Turns ratio 1:1". DCR 104/120/64/56 Ω. Nhãn "4:1" trong thread log sai. Nối 4:1 (sơ cấp nối tiếp, thứ cấp song song) là của prototype, thấp hơn 11,7 dB. Cực tính suy từ bảng nối dây của người ráp.
- **Biến áp vào = Edcor WSM10K/10K 1:1**, DCR 350/350 Ω. Board không có pad vào (R6 có pad 2k2/220/2k2 và 1:1,5).
- **B+ = 255 V** (TL783, 47 + 470 Ω và 100k); thread nói khoảng 250 và 260 V. R6 dùng 290 V.

**Kết quả** (thẻ 6AS6 mới; Bias 0,5, Drive 0,15, Output 0,15; `evidence/r7_response_2026-12-23.txt`, `evidence/r7_thd_2026-12-23.txt`)

| | R6 10k | R7 10k | R6 600 | R7 600 |
|---|---|---|---|---|
| TR, gain 1 kHz | −5,0 | +12,0 | −6,2 | +7,0 |
| P1 | +2,9 | +21,2 | +1,7 | +16,2 |
| P1 + Overdrive | +13,5 | +43,7 | +12,3 | +38,7 |
| PK1 / PK4 | −1,8 / −5,6 | +19,5 / +9,9 | −2,9 / −6,7 | +14,6 / +5,0 |
| TR, 50 Hz / 100 Hz | +2,0 / +0,4 | +4,1 / +2,7 | +0,9 / +0,2 | −10,5 / −5,1 |
| TR +4 dBu, H2/H3/H4 | −47/−63/−95 | −15/−14/−20 | −46/−63/−95 | −17/−14/−21 |
| P1 +4 dBu, H2/H3/H4 | −22/−46/−67 | −29/−12/−41 | −22/−46/−66 | −31/−12/−32 |

- Méo của R7 ở +4 dBu bắt đầu từ V1: `V1_P` có H3 −14 dB trước khi vào 6AS6, vì không có pad vào. Người thiết kế về sau (10/2012) gợi ý pad 12…20 dB; không có trên board nên không thêm.
- LPF bật: 1 kHz −46,4 dB (R6 −41,6).
- **Dải L của TR_OUT** (một cuộn; ẩn số, không chỉnh theo đích). TR, tải 10k, dB @20/30/50/100 Hz: 5 H −23,8/−14,9/−2,3/+4,8; 15 H −13,0/−2,5/+5,0/+1,2; 35 H −4,4/+2,3/+1,4/+0,4. Đỉnh trầm chạy 75 → 44 → 33 Hz. Tải 600 Ω gần như không đổi (50 Hz −10,5…−10,7), vì tải quyết định. `sync_map.tsv`: `TR_OUT_LM` = 15 H PROXY (trước là 8 H; các bảng R7 phía trên đo ở 8 H). Một XS1100 đo 24 H @100 Hz với hai cuộn nối tiếp, tức khoảng 6 H một cuộn ở mức nhỏ (`xs1100_measured`). L tăng vài lần theo mức (một biến áp Edcor khác: 5 đến 35 H); máy này chưa ai đo. Dải 6–35 H là bất định chính của tiếng trầm.
- Đồ thị của người thiết kế (+4,0/+1,8/+0,9/+0,5 dB @20/30/50/100 Hz; prototype nối nhầm biến áp vào, chuẩn yếu): R7 ở 8 H không khớp; chỉ gần ở 35 H và trên 30 Hz.
- dk và ngspice: lệch gain ≤ 0,04 dB, H2…H4 ≤ 0,35 dB. Chỉ chứng minh bộ giải.
- **Còn là phỏng đoán:** thẻ đèn (mọi thẻ UNVERIFIED), L và hệ số ghép hai biến áp, bão hòa lõi (chưa mô hình), cực tính TR_OUT, R_METER, nấc TRIM1, chiều wiper pot ra.
- Chủ project chưa duyệt gì ở đây.

#### DSP sinh từ R7 (`dsp/source/rudetube_dk.h` c5f5f759, 2026-12-23)

**Lỗi bộ giải ĐÃ SỬA (2026-12-23).** Trước đây tín hiệu to làm bộ giải bỏ dở mẫu và dùng lại điện áp đèn cũ (`evidence/solver_not_converged_r7.txt`).
- Nguyên nhân: giới hạn số vòng của `setRtMode(true)` trong runtime của kit. Kit nhánh `fix/solver-converge` bỏ giới hạn đó và thêm kernel đèn stereo SIMD (Highway 1.4.0, header và giấy phép ở `dsp/source/hwy`). CPU không hỗ trợ thì chạy đường scalar, cùng nghiệm. Ma trận mạch (`dsp/source/rudetube_dk.h`) không đổi.
- 13 cấu hình x 8 điểm (tới 15 kHz 0 dBFS, Drive tối đa): **0 mẫu lỗi**; null xấu nhất −100,0 dB so với nghiệm hội tụ (`evidence/solver_converged_r7.txt`). `verify-cpp` nay chạy đúng chế độ của plugin.
- Vặn núm, mono, reset, NaN/Inf, block 1/64/513, cấp phát bộ nhớ trong `process()`: đạt (TR và P1_OD2).
- Sửa thêm: dừng rồi chạy lại còn sót âm cũ (`dsp/source/PluginProcessor.h` không reset khi tần số lấy mẫu không đổi). `callback_rt` có phép thử, trước sửa FAIL.

Thiết lập:
- Mức: `--vfs-in 2.186` thay pad 16 dB (0 dBFS = +6 dBu vào mạch, −18 dBFS = −12 dBu), mạch giữ nguyên. `--vfs-out 13.79`: 0 dBFS = +22 dBu ra. Triode mặc định ở mức danh định ra −13 dBFS, không clip.
- Mặc định: Drive 0,5 và Output 0,15 (đều 12 giờ), Bias 0,5 hành trình (điểm đo của R7; núm log nên quá 12 giờ).
- 13 cấu hình: TR, TR_OD1/2, P1, P1_OD1/2, PK1…PK4, P1_SQ, P1_OD2_PAD, TR_LPF. **Bỏ ra:** PK1…4 với Overdrive/Squish/Pad; LPF ngoài TR thường; Pad ngoài P1_OD2; Squish ngoài P1 thường; ngõ DI; relay bypass.
- Cắt một chỗ ở `SWA_2`: S1 = V1 + 6AS6, S2 = V2 + biến áp ra. 8x, trễ 79 mẫu.

Kết quả:
| Phép đo | Kết quả | File |
|---|---|---|
| ngspice 1 kHz, 13 cấu hình, −30…+6 dBu, mạch chưa cắt | Lệch gain ≤ 0,011 dB, hài ≤ 2 dB (hài yếu). 58/65 đạt; 4 lần ngspice/ngưỡng hỏng, đổi bước thì đạt; 3 lần TR_LPF **FAIL** null C++/Python (−88,7…−118,5, ngưỡng −120) | `evidence/verify_cpp_r7_spice.txt` |
| Header đã cắt so với chưa cắt | Null ≤ −82 dB, đạt 52/52 (13 cấu hình x −30/−12/0/+6 dBu) | `evidence/verify_cpp_r7_product.txt` |
| audit-diff | **FAIL**: 3 tiếp điểm hở, vài hài quá 0,2 dB; gain ≤ 0,08 dB | `evidence/audit_diff_r7.txt` |
| os-pick | TR đạt ở 8x; P1_OD2 **không mức nào đạt** (8x còn quá 31 dB alias) | `evidence/os_pick_r7_TR.txt`, `evidence/os_pick_r7_P1_OD2.txt` |
| Điểm cắt ở +6 dBu, ngưỡng −60 dB | **FAIL** TR mọi núm tối đa (−55,5) và P1_OD2 15 kHz (−58,7) | `evidence/partition_r7.txt` |
| audit-4b 60/1k/5k Hz, −30/−12/+6 dBu | 39/39 lần chạy không FAIL (trước 32/39); verdict của công cụ là BỎ QUA (sai khác dưới ngưỡng nghe). TR_LPF 5 kHz null −59,1 dB, đạt theo luật lệch pha, bằng bản cũ | `evidence/audit4b_r7.txt` |
| CPU stereo, 48k, 1 nhân, trước → sau | TR 1 kHz −18/0 dBFS: 89 → 20 %, 105 → 30 %; 15 kHz: 110 → 31 %, 195 → 55 %. P1_OD2 1 kHz: 92 → 26 %, 102 → 32 %; 15 kHz: 181 → 53 %, 216 → 59 % | `evidence/cpu_product.txt` |
| Alias P1_OD2 0 dBFS, 3,1 / 5,0 kHz | 8x −39,5 / −35,5 dBc; 16x −48,3 / −44,4; 32x −61,1 / −53,8. **Chưa sửa** | `evidence/alias_r7.txt` |
| VST3, pluginval mức 10 | Build không cảnh báo, CTest 3/3, pluginval đạt (Linux) | `evidence/pluginval.txt` |

- Trầm 20…200 Hz: DSP trùng ngspice trong 0,04 dB (`evidence/lf_response_r7.txt`). TR mặc định, dB so với 1 kHz: 20 Hz −13,0; 30 −2,5; 45 +5,3; 60 +3,6; 100 +1,2. Đỉnh là cộng hưởng `TR_OUT_LM` (15 H, PROXY) với C15 1u, không phải lỗi DSP.
- **`TR_OUT_LM` 15 → 6 H (23/12).** Hai nguồn về đúng linh kiện: đồ thị hãng `XS1100_PLOT.pdf` cho 3…9 H ở từ thông gần mức demo; một máy trên groupdiy 46200 đo 24 H nối tiếp = 6 H một cuộn. TR mặc định, dB so với 1 kHz: 30 Hz −2,5 → −13,0; 50 Hz +5,0 → +0,3; 70 Hz +2,6 → +7,4; 100 Hz +1,2 → +3,9. DSP khớp ngspice trong 0,04 dB (`evidence/lf_response_6H.txt`). Số trầm ở các dòng trên là của 15 H. Ngược lại: đồ thị của người thiết kế chỉ khớp khoảng 35 H, nhưng prototype đó nối nhầm biến áp vào. Chưa mô hình: L tăng theo mức, tổn hao lõi. PROXY, chưa nghe.
- DEMO đầu tiên (pentode Overdrive) có khoảng 20 chỗ nhảy nhỏ do lỗi cũ; đã render lại bằng DSP mới, cùng thiết lập.

## CPU (mỗi phiên bản DSP, cùng máy)

| DSP | Netlist | CPU | Cách đo | Null với oracle |
|---|---|---|---|---|
| `dsp/source/rudetube_dk.h` c5f5f759 + runtime mới (kernel đèn SIMD) | `RUDETUBE_R7.net` (`850ee2a6`) | Stereo Linux, TR, 1 kHz 0,05/0,5/2 FS; 15 kHz 0,5 FS: 48k `21/28/28; 50 %`, 96k `21/28/28; 51 %`, 192k `21/28/29; 51 %`. Load 1,2 | `gmk.py os-pick --cpu-only --dsp dsp` (`evidence/cpu_product.txt`) | xem khối R7 |
| `dsp/source/rudetube_dk.h` c5f5f759 (8x, cắt `SWA_2`, 13 cấu hình; runtime cũ 550b225, đã thay) | `RUDETUBE_R7.net` (`850ee2a6`) | Stereo Linux, TR, 1 kHz 0,05/0,5/2 FS; 15 kHz 0,5 FS: 48k `84/90/87; 171 %`, 96k `80/91/86; 173 %`, 192k `80/90/87; 174 %`. Load 2,4…2,7. S1 chiếm khoảng 2/3 ở 1 kHz | `gmk.py os-pick --cpu-only --dsp dsp` (`evidence/cpu_product.txt`) | xem khối R7 |
| `dsp/source/rudetube_dk.h` (monolithic DK, 2x OS, 12 configs, 0 linearize) | `RUDETUBE_R4.net` (`c22cece7`) | Stereo Linux (`os-pick --cpu-only`): 48k `22.98–26.84%` (15k `33.37%`), 96k `23.01–27.73%` (15k `33.38%`), 192k `39.58–47.53%` (15k `60.02%`) | `gmk.py os-pick --cpu-only --dsp dsp` (`evidence/superseded/cpu_linux.txt`, `evidence/superseded/cpu_product.txt`) | `-88.9..-92.4 dB` @1 kHz (`evidence/superseded/audit4b_1000.txt`), `-64.9..-65.0 dB` @5 kHz (`evidence/superseded/audit4b_5000.txt`) vs Oracle 8x |

## Trả lại từ DSP

- `os-pick` (auto-linearize) đẩy `P_DRIVE=1, P_OUT=1` ở `-10 dBu` / `+6 dBFS` khiến 16x Oracle lỗi Newton `5275` mẫu do model đèn `EF86`/`6AS6`/`E88CC` trong `spice/models.lib` chưa có tham số dòng lưới dương (`GG/XI/CG`) để kẹp quá tải hở mạch (đã mở ở `## Gap`). Đã chạy `os-pick --no-auto` PASS ở `-30,-10 dBu` (`--os 2`, `+6 dBFS stable`).


## R5 Final DSP & Audit-4b (`RUDETUBE_R5.net` `acf70ffb`, `gmk_dk_runtime.h` `8abe49e2`)
- Bridge: `--cut T1_SEC,V2_G_IN,OUT_POT_W --os 2 --vfs-in 1.0 --vfs-out 4.0 --table 2,3,256 --table-fs 88200,96000,192000` (9 configs: `TR, P1, PK1, PK2, PK3, PK4, TR_OD, P1_OD, TR_LPF`).
- `dsp/run.py check`: 5/5 PASS; silence floor `-169.3 dBFS` (`<= -120 dBFS`), 0 warnings (`-O3 -Wall -Wextra`), 0 NaN/Inf.
- Stereo CPU (`reports/cpu_R5_daw_stress.txt`): 44.1 kHz `6.2–9.5%`, 48 kHz `7.0–10.3%`, 96 kHz `7.5–10.2%`, 192 kHz `14.6–21.0%`.
- `audit-4b` vs 8x 4a Oracle (`reports/audit4b_R5_TR_1k.txt`, `reports/audit4b_R5_P1_1k.txt`, `reports/audit4b_R5_TR_OD_1k.txt`): null `-77.7` to `-78.4 dB`, H2/H3 `<= 0.1 dB`, alias `< -144.9 dBc` (kết luận BỎ QUA).

## R5v2 — 2026-12-20: Studio Calibration (+4 dBu = -18 dBFS), 4 Hardware Upgrades, Zero-Spike P_DRIVE Runtime
- **Netlist**: `netlist/RUDETUBE_R5.net` sha256 `16d60923` (`R_L1 = 182` ohm official Toko `181LY-104J` datasheet max DCR, `ds_toko_10rb`).
- **Models**: `spice/models.lib` sha256 `3c60adc9`:
  - `EF86`: 248-pt Philips/Valvo 1966 datasheet curve-fit (`sources/curves/EF86_curves.csv`, `Ia med=2.45%`, `Ig2 med=8.71%`, `UNVERIFIED` plot-digitized + `ISG/NG` proxy).
  - `6AS6`: 2,512-pt GE+Raytheon datasheet curve-fit (`sources/curves/6AS6_curves.csv`, `Ia med=5.16%`, `Ig2 med=11.22%`, `UNVERIFIED` 4-pin + `ISG/NG` proxy).
  - `E88CC`: retained JJ 26-pt curve-fit (`med=3.04%`, already optimal).
- **Map**: `sync_map.tsv` sha256 `f1e0c4c2` (`T2_DCR_P = 208`, `T2_DCR_S = 60` official Edcor `XS1100` 4:1 spec, `ds_edcor_xs1100`; `T1_LM/DCR/K` and `T2_LM/K` remain honest `PROXY`).
- **Bridge & Calibration**: `--cut T1_SEC,V2_G_IN,OUT_POT_W --os 2 --rs 150 --load OUT_HOT,OUT_COLD=10k --vfs-in 13.79 --vfs-out 13.79 --table-vin 0.8 --table 2,3,256 --table-fs 88200,96000,192000` (studio `-18 dBFS = +4 dBu`, `0 dBFS = +22 dBu`, matching Culture Vulture Super 15 `+4 dBu` nominal / `+22 dBu` MOL).
- **Kit Runtime (`gmk_dk_runtime.h` sha256 `2ef0efd3`)**: Eliminated 1.50 MB `tblWork` eager blend in `tblRebindPot()` via on-the-fly 2-slice stencil blending (`tblInterpR2`), dropping live 5 Hz `P_DRIVE` sweep stereo CPU @ 48 kHz from `389–418%` (max block `1,090%`) to `8.25–12.01%` (flat vs static `7.36–11.05%`).
- **Evidence**: `dsp/run.py check` 5/5 PASS; `evidence/superseded/cpu_r5_v2_pdrive_sweep.txt`; `evidence/superseded/audit4b_r5v2_TR_1k.txt` (`H2 -33.2/-33.2`, `H3 -46.9/-46.9`, `H4 -74.9/-74.9 dBc`, `=> BỎ QUA`); `evidence/superseded/audit4b_r5v2_TR_15k.txt` (alias `-101.1 dBc`, `=> BỎ QUA`).

## R5v3 — 2026-12-20: 3 Circuit Fixes, GMK 0.16.31 RT-Safe Re-Bridge, TDD 3-Gate Green
- **Netlist**: `netlist/RUDETUBE_R5.net` sha256 `771c1a40` (Builder 2a fixes: `T2` secondary polarity swapped `S_TOP=OUT_COLD S_BOTTOM=OUT_HOT`; `C_LPF` `68n` -> `680p`; `C5` `1u` -> `10u`; cả ba đều KHÔNG có nguồn phần cứng, bỏ ở R6). `P_BIAS RHEOSTAT 10kA` retained as-is (matches schematic GroupDIY #45502 post #127; `gmk/spice.py` treats `RHEOSTAT` simulation position linearly while `gmk/dk/common.py:_pot_skew` applies `10kA` taper for host knob travel).
- **Models & Map**: `spice/models.lib` sha256 `3c60adc9`, `sync_map.tsv` sha256 `f1e0c4c2` (unchanged from R5v2).
- **Re-Bridge & Headers**:
  - `dsp/source/gmk_dk_runtime.h` sha256 `1e1ddcee` (GMK `0.16.31` RT-safe, deterministic `reset()`, stereo crossfade, pot smoothing stride `8 -> 2`).
  - `dsp/source/rudetube_dk.h` sha256 `5fc90c68` (`--cut T1_SEC,V2_G_IN,OUT_POT_W --rs 150 --load OUT_HOT,OUT_COLD=10k --table 2,3,256 --table-fs 88200,96000,192000 --table-vin 0.8`, 9 configs: `TR, P1, PK1..4, TR_OD, P1_OD, TR_LPF`).
  - `dsp/source/CompModel.h` sha256 `01b9905c`, `dsp/source/Params.h` sha256 `74479d64`, `dsp/source/Block.h` sha256 `32375016`.
  - `dsp/source/net_consts.h` sha256 `3dadd363` (regenerated from `RUDETUBE_R5.net` `771c1a40`, replacing stale R4 `6c8d068a`).
- **Verification**:
  - `dsp/run.py check` (`dsp/CHECK_RESULTS.json`): **5/5 PASS**, `alloc=0 free=0 failures=0`, `daw_stress_44k: cpu=14.2% peak=0.14`, `latency=69` at `44.1/48/88.2/96/192 kHz`.
  - `/tmp/tdd_3gate/tdd_3gate_harness.cpp` (`-O2 -Wall -Wextra -Werror`): **0 RED FAILURES**; `-fsanitize=address,undefined` smoke: 0 ASan/UBSan errors, 0 leaks.
  - `r5v3_probe.cpp`: `prepare(48000,512) = 3825.51 ms`, wet impulse peak `+0.11211` @ sample `69` (`+` in-phase), 1 kHz `phase_diff=1.07°`, `Mix=0.5` `vs_inphase_sum=-0.00 dB`, `24 Hz vs 1 kHz = -0.63 dB`, `reset repeat max_abs_diff = 0.000e+00`.
  - `evidence/superseded/audit4b_r5v3_TR_1k.txt` (`+10 dBu`, `--params '{"pot_P_DRIVE":0.15,"pot_P_OUT":0.15}'`): `gain B/A -0.163 dB`, `pha +0.01°`, `null -68.0 dB` (PASS, `=> GHI`), `H2 -33.2/-33.4`, `H3 -46.9/-46.9`, `H4 -74.9/-74.9 dBc`, alias `-136.2 @1014 Hz dBc` (kết luận BỎ QUA).
  - `evidence/superseded/audit4b_r5v3_TR_15k.txt` (`+4 dBu`, `--params '{"pot_P_DRIVE":0.15,"pot_P_OUT":0.15}'`): `gain B/A -0.305 dB`, `pha -0.27°`, `null -46.5 dB` (PASS, `-96.3 dB` post gain+phase, `=> GHI`), alias `-148.9 @9000 Hz dBc` (kết luận BỎ QUA).

## Wave 2B Upgrades (gmk_dk_runtime.h 895b639d, CompModel.h 1a217a36)
- `gmk_dk_runtime.h` (`895b639d`): Deterministic binary disk cache (`gmk_tbl_v2`, 128-bit FNV-1a key + 64-bit word payload checksum + atomic temp rename + `GMK_TBL_CACHE=0` kill switch) + process-wide `std::shared_ptr` stage dedup (`prepare()` 48k warm disk 57.68 ms / in-process 2.11 ms; bit-exact null `0.000e+00`).
- `CompModel.h` (`1a217a36`): Stride-1 pot smoothing (15 ms 1-pole, `1e-6` snap), equal-power (`sin`/`cos`) 12 ms mode crossfade (96k mode-switch CPU `130.1% -> 28.0%`), and constant-latency selectable `2x/4x` OS (`kOs=2, kOsMax=4`, `kLatencyOs=14`, `delta=0`, 15 kHz `-6 dBFS` aliasing improved `+8.66` to `+21.88 dB`).

## RG Regeneration — 2026-12-21 (runtime `37340a63`, V3 3-stage `--cut T1_SEC,V1_P --cut-load on`, no `--table`, `--os 4 --os-max 4`)
- **Headers**: `dsp/source/gmk_dk_runtime.h` `37340a63`, `dsp/source/rudetube_dk.h` `257e871f`, `dsp/source/CompModel.h` `95bf4c8b` (partition loading errors: `T1_SEC -161.2..-161.4 dB`, `V1_P -83.3..-84.8 dB`, end-to-end `-83.3..-84.8 dB`).
- **`dsp/run.py check`**: **5/5 PASS**, `alloc=0 free=0 failures=0`, `daw_stress_44k: cpu=54.7% peak=0.00 (limit <=16.0, cpu<100%)`, `latency=76` at `44.1/48/88.2/96/192 kHz`.
- **`evidence/superseded/verify_cpp_r5_p4dBu.txt`** (`--os 4 --oracle-spice --level 4`, `rc=0`): **9/9 PASS**, null `-83.31..-87.76 dB` (`<= -60 dB`), dc `1.7e-06..3.1e-05 V` (`<= 1e-4 V`), oracle ngspice PASS (`diff 0.0003 dB`, max harm diff `0.16 dB`, max residual `-100.7 dBc`). Superseded `-20 dBu` verify_cpp moved to `evidence/superseded/`.
- **`evidence/superseded/audit4b_r5_1k.txt` & `evidence/superseded/audit4b_r5_5k.txt`** (`-10/4/14 dBu`, `rc=0`, 0 `SỬA`/FAIL): 1 kHz null `-111.9/-104.3/-93.9 dB` (gain `-0.004 dB`), 5 kHz null `-82.4/-82.4/-81.8 dB` (gain `±0.000 dB`), alias `-161.8..-96.5 dBc`.
- **`evidence/superseded/cpu_product.txt`** (`os-pick --cpu-only --dsp dsp`): **REAL FAIL (>= 95%)** — 1 kHz `0.50 FS` = `96.34% @ 48k`, `96.85% @ 96k`, `99.33% @ 192k`; clip `2.00 FS` = `96.69/97.21/99.50%`; 15 kHz `0.50 FS` = `187.28/188.35/190.56%`. Block status remains `THEORY` (not promoted to `PASS`) pending CPU optimization or table/solver speed-up.
- **`evidence/superseded/pluginval_r5_s10.txt`** (Linux Release VST3 + CTest `3/3 PASS` + `pluginval v1.0.4` strictness 10): `SUCCESS` (`rc=0`). `dsp/build/` deleted before commit.
- **`curve_EF86.txt` & `curve_6AS6.txt`**: untouched (`UNVERIFIED`).

## Wave 2 Rerun — 2026-12-22 (runtime `f58b3ff7`, L2_SYM5 `V3A nv 7->5`, `rudetube_dk.h` `36e6bc32`, `--os 4`)
- **Headers**: `dsp/source/gmk_dk_runtime.h` `f58b3ff7`, `dsp/source/rudetube_dk.h` `36e6bc32`, `dsp/source/CompModel.h` `95bf4c8b`, `netlist/RUDETUBE_R5.net` `771c1a40`, `spice/models.lib` `3c60adc9` (block status remains `THEORY`, NOT frozen, NOT accepted; `EF86`/`6AS6`/`E88CC` remain `UNVERIFIED`, with `E88CC` passing plate `curve-check` at `max=8.06%`/`med=3.04%` (`method=missing`, grid-current proxy), while `EF86` fails at `52.12%` and `6AS6` fails at `63.10%`).
- **`evidence/superseded/verify_cpp_r5_p4dBu.txt`** (`--os 4 --oracle-spice --level 4`, `rc=0`): **9/9 PASS**, `nl=8` (down from `10`), nulls `-83.31..-87.76 dB` (`<= -60 dB`), dc `1.7e-06..3.1e-05 V` (`<= 1e-4 V`), CPU `919.5..1050.8 ns/spl` (`17.65..20.18% @ 192k`, `5.0..5.7x RT`, down from `43.15..50.11%`); oracle ngspice PASS (`gain +13.337 vs +13.337 dB`, diff `0.0003 dB`, max harm diff `0.16 dB`, max residual `-100.7 dBc`).
- **`evidence/superseded/audit4b_r5_1k.txt` & `evidence/superseded/audit4b_r5_5k.txt`** (`-10/4/14 dBu`, `rc=0`, 0 `SỬA`/FAIL): 1 kHz null `-111.9/-104.3/-93.9 dB` (gain `-0.004 dB`, phase `-0.00°`, alias `-161.8/-153.2/-134.1 dBc`); 5 kHz null `-82.4/-82.4/-81.8 dB` (gain `+0.000/+0.000/-0.000 dB`, phase `-0.00°`, alias `-149.7/-154.6/-96.5 dBc`, verdict `BỎ QUA`).
- **`dsp/run.py check`** (`dsp/CHECK_RESULTS.json`): **5/5 PASS**, `alloc=0 free=0 failures=0`, `daw_stress_44k: cpu=27.0% peak=0.00 (limit <=16.0, cpu<100%)` (down from `54.7%`), `latency=76` at `44.1/48/88.2/96/192 kHz`.
- **`evidence/superseded/cpu_product.txt`** (`os-pick --cpu-only --dsp dsp`, prepended with `gmk.py dsp-stamp` for `f58b3ff7`/`36e6bc32`): **PASS < 95% ceiling** (down from `96.34..190.56%`):
  - **48 kHz**: `0.05 FS = 30.72%`, `0.50 FS = 35.50%`, `2.00 FS (clip) = 38.34%`, `15 kHz 0.50 FS = 70.33%`.
  - **96 kHz**: `0.05 FS = 30.15%`, `0.50 FS = 37.14%`, `2.00 FS (clip) = 39.41%`, `15 kHz 0.50 FS = 72.05%`.
  - **192 kHz**: `0.05 FS = 32.07%`, `0.50 FS = 39.58%`, `2.00 FS (clip) = 40.49%`, `15 kHz 0.50 FS = 73.34%`.
- **CTest (`/tmp/rt_build`, `VDL_BUILD_PLUGIN=ON -DVDL_JUCE_DIR=/tmp/juce`, Release)**: **3/3 PASS** (`core_check` 6.86 s, `runtime_check` 1.24 s, `callback_rt` 2.81 s; total 10.90 s).
- **`evidence/superseded/pluginval_r5_s10.txt`** (`pluginval 1.0.4 --strictness-level 10 --validate-in-process --skip-gui-tests --timeout-ms 120000 /tmp/rt_build/VDLComp_artefacts/Release/VST3/RudeTube.vst3`, stamped with `gmk.py dsp-stamp` for `f58b3ff7`/`36e6bc32`, seed `0x38d7f81`): **`SUCCESS`** (`rc=0`).
- **`gmk check`**: `rc=0` (`PASS KÈM 1 ACCEPT CHƯA DUYỆT`). **`gmk check --release`**: expected `FAIL` (`rc=1`) because R5 block status remains `THEORY` (`EF86`/`6AS6`/`E88CC` remain `UNVERIFIED` — `E88CC` passed plate `curve-check` `8.06%`/`3.04%` but `method=missing` + grid-current proxy, `EF86` fails `52.12%`, `6AS6` fails `63.10%`) and `targets:` is unanchored (`UNANCHORED`).

## Đèn: lỗi thật và số đo — 2026-12-23 (thẻ TẠM trong `models.lib` 503c3ae2, chưa sinh lại DSP)
- **Thẻ tạm:** EF86, 6AS6, E88CC đã đổi, đều `UNVERIFIED`; sẽ thay nếu tìm được model đo sẵn tốt hơn. Bảng Netlist chỉ khóa netlist, không chốt thẻ.
- **Rò lưới giả đã hết:** `ISG=1e-6` từng đẩy V3_G lên +2,000 V. Nay dùng `GG/XI/CG`, V3_G = 0,000 V, V3_P 114,3 → 145,9 V.
- **Dòng lưới E88CC:** đổi từ model 6922EH của A. Immler (`immler_6922eh`); lệch tối đa 2,1 % (Vg +0,1…+1,5 V, Va 140 V), 9,2 % ở Va 60 V. EF86, 6AS6: PROXY 12AX7.
- **Số hóa lại bằng WebPlotDigitizer:** E88CC lệch CSV cũ trung vị 0,39 % (p95 1,5 %). 6AS6 Raytheon Vg2 60/80/100 V: Ia 0,4…0,5 %, Ig2 0,7…2,0 %. CSV cũ dùng được.
- **Trước → sau** (dk; gain dB / H2 / H3 dBc @1 kHz; đủ số trong `evidence/tubes_before_…`, `tubes_after_R5_…`, `tubes_after_R6_2026-12-23.txt`):

| | R5, thẻ cũ | R5, thẻ tạm | R6, thẻ tạm |
|---|---|---|---|
| V3_G | +2,000 V | 0,000 V | 0,000 V |
| TR +4 dBu | −6,2 / −39,4 / −58,7 | −3,7 / −49,9 / −62,8 | −3,7 / −50,2 / −63,0 |
| P1 +4 dBu | 1,2 / −22,0 / −51,6 | 3,3 / −22,3 / −45,5 | 3,3 / −22,3 / −45,6 |
| P1_OD +4 dBu | 9,2 / −9,9 / −43,3 | 9,9 / −8,0 / −27,7 | 9,9 / −7,8 / −27,2 |

- dk và ngspice khớp (R6: gain ≤ 0,004 dB). Điều đó chỉ chứng minh bộ giải, không chứng minh phần cứng. R5 thẻ tạm, P1_OD Drive 0,5: ngspice dừng "Timestep too small", chỉ có số dk.
- **Kiểm bằng nguồn độc lập:**
  - EF86, bảng Mullard (không dùng khi fit; Ra 100k/220k, 200…400 V): gain −0,3…+0,7 dB (thẻ cũ −1,1…−11,1), Ik +1…+15 %. ĐẠT về gain.
  - E88CC, điểm JJ 90 V/−1,3 V: 15,0 mA (sheet 15). ĐẠT.
  - (Thẻ 6AS6 cũ; thẻ mới xem mục "Thẻ 6AS6 đổi theo vùng làm việc R7".) 6AS6, breadboard của alexc (triode, 245 V, Ra 100k): đo x11…x19, thẻ cũ x23 nếu cathode có tụ thoát, x12,7 nếu không. Bài không ghi có tụ hay không.
  - 6AS6, vibrolax (pentode, Rk 220 Ω / 5,2k): đo 1,7 / 0,9 mA, thẻ tạm 1,98 / 1,92. KHÔNG ĐẠT ở bias sâu: Ig2 của thẻ tắt hẳn khi Vg1 < −Vg2/MU.
  - 6AS6, đồ thị Tung-Sol (hãng khác): Ia đo cao hơn thẻ khoảng 35 % ở Vg2 90 V.
  - Không có nguồn độc lập: điện áp mọi nút V1, V2, V3 của máy thật, HT_AB, méo theo mức.
- **Thẻ 6AS6 tạm có Ig2 kém:** ở 0,4…2,5 mA lệch trung vị 19 % (thẻ cũ 13 %, fit Raytheon riêng 7 %).
- **Độ nhạy, xếp hạng** (`evidence/r6_sensitivity_2026-12-23.txt`; ngưỡng gain 0,5 dB hoặc hài 2 dB):
  1. Thẻ 6AS6 (hãng, Ig2): gain tới 1,7 dB, H3 tới 12 dB.
  2. `T2_LM` và tổn hao lõi: đỉnh trầm chuyển 27…53 Hz, hơn 10 dB ở 30…50 Hz; không đổi gì ở 1 kHz.
  3. HT thật (250…260 V ở vài máy, bản vẽ 290 V): gain 1,4 dB, H3 4,4 dB.
  4. EF86 (dòng ±15 %, Ig2 +30 %): gain 0,6 dB, H2 6 dB ở TR +14 dBu.
  5. Dòng lưới 6AS6: chỉ khi lái rất mạnh, H3 3…7 dB.
  - Không đáng kể: thẻ và dòng lưới E88CC, dòng lưới EF86, DCR của T2, `T1_LM`. Chưa định lượng: bão hòa lõi T1/T2.
- **Chạy lại khi có thẻ mới** (thay dòng `.MODEL` trong `spice/models.lib`, chạy trong thư mục project, `G` = `gmk.py` của kit):
  ```
  S=SW_MODE=LO,SW_KSRC=LO,SW_PKA=LO,SW_PKB=LO,SW_OD=LO,SW_LPF=LO,P_BIAS=0.5,P_DRIVE=0.15,P_OUT=0.15
  # P1: SW_MODE=HI; PK1: thêm SW_KSRC=HI; overdrive: SW_OD=HI; lái mạnh: P_DRIVE=0.5
  A="netlist/RUDETUBE_R6.net --models spice/models.lib --map sync_map.tsv --gnd GND,0V --set $S"
  IO="--rs 150 --load OUT_HOT,OUT_COLD=10k --in IN_HOT,IN_COLD --out OUT_HOT,OUT_COLD"
  N=V1_P,V1_G2,V1_K,V2_P,V2_G2,V2_K,V2_G,V3_P,V3_G,V3_K,HT_AB
  $G dk op $A --print $N; $G spice op $A --print $N
  $G spice ac $A $IO --f 10:20000:40 --csv ac.csv
  $G dk thd $A $IO --levels -10,4,14 --ppc 128 --per 400     # rồi spice thd cùng tham số
  # ngspice báo "Timestep too small": đổi --ppc 100 hoặc 160
  ```
- **EF86 52,12 % là bằng chứng cũ:** 6 hàng −3,5 V từng chép từ −3,0 V; CSV hiện tại đúng, `curve-check` chạy lại: max 25,99 %, median 2,60 %.
- **6AS6:** GE và Raytheon lệch nhau (cùng điểm −4 V: GE/Raytheon trung vị 1,42), không trộn được. V2 làm việc ở Vg2 22…92 V; chỉ Raytheon có đường Vg2 60/80/100 V.
- Thêm tham số vào phương trình Koren (độ dốc, gối, điện áp tiếp xúc) đã thử: gain/Ik gần như không tốt hơn. KHÔNG mở rộng engine cho việc này.

### Thẻ 6AS6 đổi theo vùng làm việc R7 (2026-12-23)

`evidence/r7_6AS6_cards_2026-12-23.txt`. Vùng lấy từ `spice op` R7 qua Bias 0…1 và biên độ tín hiệu tới +4 dBu; chỉ so với đường Raytheon.

| | Thẻ cũ (MU 30,051) | Thẻ mới (MU 25,17) |
|---|---|---|
| Ia, cả vùng: trung vị / p90 | 5,6 / 26 % | 12,2 / 30 % |
| Ig2, cả vùng | 97 / 100 % | 13 / 67 % |
| Ia quanh điểm tĩnh | 3,7 / 13 % | 7,9 / 22 % |
| Ig2 quanh điểm tĩnh | 63 / 100 % | 7,6 / 16 % |
| gm, rms | 15 % | 19 % |
| Gain triode, đo x11 (giả định Rk không có tụ thoát) | x12,7 | x11,6 |
| R7 TR −10 dBu, 10k: gain, H2/H3 | +12,7; −30,3/−31,5 | +11,4; −30,7/−31,5 |
| R7 P1 −10 dBu, 10k | +20,9; −20,0/−31,7 | +20,2; −19,4/−32,1 |
| R7 TR +4 dBu, 10k (400 chu kỳ) | +7,0; −17,7/−13,9 | +5,7; −17,5/−13,9 |
| R7 P1 +4 dBu, 10k | +12,0; −26,0/−12,2 | +11,8; −29,2/−12,2 |

- Chọn thẻ mới: thẻ cũ gần như mất dòng lưới màn ở bias làm việc, nên điện áp G2 chế độ pentode sai. Đổi lại Ia và gm kém hơn một chút. Vẫn UNVERIFIED.
- Vùng Vg2 dưới 60 V (pentode Bias dưới khoảng 0,2) không có đường đo: cả hai thẻ đều ngoại suy.
- Mọi số R5/R6 ghi trước mục này dùng thẻ cũ. Không đổi engine.
