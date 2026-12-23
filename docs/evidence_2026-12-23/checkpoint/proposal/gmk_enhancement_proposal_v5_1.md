# GMK Enhancement Proposal V5.1 — Kit Arsenal, BATROC-Style S0 Digging & Surgical Unlocks

**Ngày đối chiếu:** 2026-12-24  
**Phạm vi đồng bộ live:** `guccigascon-afk/VSTRIPX_FINAL_ALL` (`feat/v1-kit-and-vstripx` @ `3a060705`, PR `#38` `fix/bjt-be-breakdown` @ `2b676c1a`) & `guccigascon-afk/gmk-gears` (`main` @ `943df683`, `feat/mp573-be-breakdown` @ `04ed1a2a`, `feat/mp573-t2-cpu` @ `65c69250`).

**Nguyên tắc cốt lõi V5.1 (trọng tâm là BỘ KIT / ARSENAL tái sử dụng cho MỌI gear tương lai, không làm plugin thủ công dùng xong bỏ):**
1. **Không lập plan mới, không đổi thứ tự milestone** (`M1 Rude Tube → M2 ngfit2 → M3 TS500 → M4 MP573/VSX → M5 Clean-Room`).
2. **Zero AI-police bloat:** Không thêm Stop hook, không thêm prompt-policing, không thêm thin CLI-to-MCP wrapper. Thay bằng **Arsenal thật** (kho dữ liệu sơ cấp, connector trả CSV/spec thật, máy kiểm CI tự động) để con đường ngắn nhất của một agent lười cũng là con đường đúng.
3. **Bỏ qua bài toán LICENSE repo** (chủ repo xác nhận sẽ tải zip về máy và gỡ repo công khai sau khi hoàn thiện kit; các tool GPL chỉ dùng out-of-process trong CI/test, không link vào plugin).
4. **Luật bằng chứng:** Mọi claim đều có SHA/file/URL/output chạy thật nguyên văn; mọi mục chưa xác minh trực tiếp gắn nhãn **`ĐOÁN`**.

---

## 1. Nâng Cấp Kiến Trúc Cho Bộ Kit: "BATROC-Style Multi-Hop S0" (Chữa Bệnh Search Phẳng)

**Chẩn đoán điểm mù hiện tại của S0 (`sources.py` / `ROLE: HW`):**  
Khi tìm dữ liệu phần cứng, agent hiện tại chỉ search phẳng đúng tên gear (`"MP573 THD"`, `"vari-mu SPICE"`), đụng tường rồi gắn `UNVERIFIED` / `"vari-mu: nothing found"` trong `coverage.tsv`.

**Giải pháp cấp Bộ Kit — Quy trình nhảy 4 bước (4-Hop Hardware Provenance Graph, học từ `batroc-e-diggin`):**
1. **Hop 1 — Mổ Seed thành đồ thị linh kiện & khối mạch (Component/Block Graph):** Không search theo SKU đơn lẻ; tách ngay thành biến áp, đèn/transistor, khối khuếch đại (`MP573` → `VTB9045` + `BA283NV`/`BC550C` + `BA283AM`/`2N6488` 70 mA + `VTB1847`).
2. **Hop 2 — Nhảy sang anh em cùng mạch / mã tương đương (Sibling & Cross-Ref Graph):** `VTB1847` ↔ `VTB1148` ↔ `VTB9049` ↔ `LO1166` ↔ `Sowter 1717` ↔ `EA1166`; `MP573` ↔ `Neve 1073/1290` ↔ `AML ez1073` ↔ `EZ1290`; `vari-mu` ↔ `6386` / `ECC189` (`6ES8`) / `6BA6` (`EF93`, `5749`, `6K4P-EV`) / `6BC8`.
3. **Hop 3 — Quét Kho Sơ Cấp Chuyên Ngành (Structured Vault Matrix — Anh/Nhật/Nga/Đức):**
   - **Đèn (Tubes):** [Frank's Electron Tube Pages](https://www.google.com/search?q=http%3A%2F%2Ftubedata.org%2F) (`tubedata.org`), [DuncanAmps SPICE](https://www.google.com/search?q=https%3A%2F%2Fwww.duncanamps.com%2Fspicemodels.html), [Ayumi's Lab (240 tube models, JP)](https://www.google.com/search?q=http%3A%2F%2Fayumi.cava.jp%2Faudio%2F), [ExtractModel V4 / uTracer (Derk Reefman)](https://www.dos4ever.com/uTracer3/uTracer3_pag14.html), [audio-projects/tube-models](https://github.com/audio-projects/tube-models), [Adrian Immler Repo](https://www.google.com/search?q=https%3A%2F%2Fwww.adrianimmler.simplesite.com%2F), [The Valve Wizard](https://www.google.com/search?q=https%3A%2F%2Fwww.valvewizard.co.uk%2FCommon_Gain_Stage.pdf), [circuit-codex (CC0 RCA RC-19)](https://github.com/TheAnalogMaker/circuit-codex).
   - **Biến áp (Transformers):** [Sowter Vintage Spec Table](https://www.google.com/search?q=https%3A%2F%2Fwww.sowter.co.uk%2Fvintage-audio-transformers.php), [Lundahl Shortform PDF](https://www.google.com/search?q=http%3A%2F%2Fwww.lundahl.se%2Fwp-content%2Fuploads%2Fdatasheets%2Fshortform_list.pdf), [CineMag App Notes (AN-101–AN-112)](https://www.google.com/search?q=https%3A%2F%2Fcinemag.biz%2Fapplication_notes%2Fapplication_notes.php), [Jensen Transformers](https://www.jensen-transformers.com/transformers/), [OEP Canford Spec Table](https://www.google.com/search?q=https%3A%2F%2Fwww.canford.co.uk%2FOEP-AUDIO-TRANSFORMERS), [UTM Industry](https://www.google.com/search?q=https%3A%2F%2Futmindustry.com%2F).
   - **Mạch & Clone Docs:** [Audio Maintenance (AML)](https://www.google.com/search?q=https%3A%2F%2Fwww.audiomaintenance.com%2Facatalog%2Faml-17-054_extended_info.html), [ElectroSmash](https://www.google.com/search?q=https%3A%2F%2Fwww.electrosmash.com%2F), [Elliott Sound Products](https://www.google.com/search?q=https%3A%2F%2Fsound-au.com%2F), AionFX / PedalPCB build PDFs.
4. **Hop 4 — Nhảy sang luận văn học thuật (DAFx/AES/arXiv) & kho `.nam` (TONE3000):** Dùng trọng số `.nam` A2 để đẩy tín hiệu test qua làm đường đối chứng ngoài.

### Chứng Minh Sống (Live Proof) Rằng Multi-Hop Phá Được 2 Điểm Tắc Của Claude

1. **Phá bế tắc dòng `S2 opto cell / tube vari-mu data` (Claude ghi trong `coverage.tsv`: `"vari-mu: nothing found"`):**
   - **Vari-Mu SPICE & Extraction:**
     - **ExtractModel V4 (uTracer)** ([dos4ever.com](https://www.dos4ever.com/uTracer3/uTracer3_pag14.html)): `"Variable mu (remote cut-off) tube modelling ... Growing LTspice library with models fitted with ExtractModel"`.
     - **ECC189 (= 6ES8) có sẵn `.subckt`:** [Adrian Immler Repo](https://www.google.com/search?q=https%3A%2F%2Fwww.adrianimmler.simplesite.com%2F) liệt kê nguyên văn `"ECC189.i5"` / `".subckt ECC189"`.
     - **6386 (Fairchild 670):** Raffensperger (DAFx-12, *"Toward a Wave Digital Filter Model of the Fairchild 670 Limiter"*) trích dẫn trong [Stanford Dissertation](https://www.google.com/search?q=https%3A%2F%2Fstacks.stanford.edu%2Ffile%2Fdruid%3Ajy057cz8322%2FKurtJamesWernerDissertation-augmented.pdf) + [Fairchild 670 Manual PDF](https://www.google.com/search?q=https%3A%2F%2Ffunkwerkes.com%2Fweb%2Fwp-content%2Ftechdocs%2FMixedProAudio%2FFairchild-670-Limiter-Manual.pdf); tương đương `6BA6 ↔ 6K4P-EV / 5749` ([tubesrule.com](https://www.google.com/search?q=https%3A%2F%2Ftubesrule.com%2Fproducts%2F6ba6-remote-cutoff-pentode)). *(Chưa tải file `.subckt` thô của `6386`/`6BA6`/`6BC8` trong phiên này → `ĐOÁN`, bước kế là lấy từ thư viện LTspice của ExtractModel V4 / Ayumi.)*
   - **Opto / Vactrol có số đo phòng lab thật:**
     - **VTL5C2 — Eichas & Zölzer (2016), Proc. SPIE 99480W** ([PDF gốc](https://www.google.com/search?q=https%3A%2F%2Fwww.hsu-hh.de%2Fant%2Fwp-content%2Fuploads%2Fsites%2F699%2F2017%2F10%2FEichas-Modeling-of-an-optocoupler-based-audio-dynamic-range-control-circuit-99480W.pdf)): đo bằng Keithley 2602B: `"RLDR > 1 MΩ for ILED < 0.07 mA ... RLDR < 300 Ω for ILED > 30 mA"`, bật `0→10 mA` `"After t = 5 ms ... RLDR < 1 kΩ"`, tắt `10→0 mA` `"After t = 500 ms ... RLDR > 1 MΩ"`, model đạt `"ESR < 2% ... ODG = −0.458"`.
     - **NSL-32** ([Datasheet chính hãng DigiKey](https://www.google.com/search?q=https%3A%2F%2Fmedia.digikey.com%2Fpdf%2FData%2520Sheets%2FPhotonic%2520Detetectors%2520Inc%2520PDFs%2FNSL-32_Rev.A_Aug.19%2C2021.pdf)): `On Resistance 200 Ω`, `Decay Time to 100kΩ after If=16mA`.
     - **T4B / LA-2A** ([UREI Manual PDF](https://www.google.com/search?q=http%3A%2F%2Fbee.mif.pg.gda.pl%2Fciasteczkowypotwor%2F%2523pro_audio%2FStudio%2FUREI-LA-2A%2520manual.pdf)): `"essentially instantaneous (10 usec) ... approximately 0.06 seconds for 50% release, 0.5 to 5 seconds for complete release"`.

2. **Phá bế tắc quanh `MP573` / `LO1166` / `BA283`:**
   - [Sowter Vintage Table](https://www.google.com/search?q=https%3A%2F%2Fwww.sowter.co.uk%2Fvintage-audio-transformers.php): `Sowter 1717` (LO1166 gapped): `1:1.7, DCR 85 Ω, +26 dBu @ 50 Hz`; `Sowter 9780` (LO2567 ungapped): `1:1.5, DCR 39 Ω, +26 dBu`.
   - [AML ez1073 Colourbook PDF](https://www.google.com/search?q=https%3A%2F%2Fmedias.audiofanzine.com%2Ffiles%2Fneve-ez1073-colourbook-472402.pdf): đủ Schematic + PCB + BOM + Calibration.
   - [Louis Woods 2019 Masters Thesis PDF](https://www.google.com/search?q=https%3A%2F%2Feprints.hud.ac.uk%2Fid%2Feprint%2F35000%2F1%2FFINAL%2520THESIS%2520-%2520Louis%2520Woods.pdf): nguồn gốc số đo biến áp `VTB1148` / `Neve 1073` mà commit `65c69250` của Claude đang viện dẫn.

---

## 2. Kết Quả Test Sống `@ADI Datasheet Intelligence Self Contained` (Nâng Cấp S0/S2)

**Đã chạy lệnh thật trực tiếp trong phiên này (`search_datasheet`, `get_datasheet_metadata`, `get_curve_data`):**
- **Quy mô kho:** `# Collection 'adi-datasheets' — 15685 parts` (Analog Devices + Linear Technology + Maxim), cung cấp sẵn bảng spec, hình PNG gốc (`get_figure`) và **CSV đồ thị đặc tuyến đã số hóa sẵn (`get_curve_data`)**.
- **Kết quả kiểm thử 7 linh kiện pro-audio thật:**
  - **`MAT12`** (*Audio, Dual-Matched NPN Transistor*): **14 CSV curves**, gồm `base-emitter-voltage-vs-collector-current`, `collector-current-vs-saturation-voltage`, `collector-to-base-capacitance-vs-reverse-bias-voltage`, `current-gain-vs-collector-current-vcb-0-v` → **đưa thẳng vào `ngfit2` không cần chấm đồ thị bằng tay!**
  - **`AD797`**: **24 CSV curves**, 61 figures, 9 spec tables. Output thật từ `get_curve_data(AD797, total-harmonic-distortion-thd-noise-vs-output-level)`:
    ```csv
    OUTPUT LEVEL (V),THD + NOISE (dB) VS = ±5V,THD + NOISE (dB) VS = ±15V
    0.01,-70.0,-70.0
    1.0,-104.0,-104.0
    1.7,-112.2,-112.2
    2.1,-79.5,-112.2
    8.0,,-105.0
    10.0,,-81.0
    ```
  - **`OP275`**: **25 CSV curves** (gồm `headroom-thd-noise-vs-output-amplitude-v-rms-rload-600-ohm-vsup-18-v`), 51 figures, 5 spec tables.
  - **`LT1028`/`LT1128`**: **38 CSV curves**, 77 figures, 11 spec tables.
  - **`OP27`**: **26 CSV curves**, 50 figures, 9 spec tables.
  - **`SSM2019`**: **21 CSV curves**, 32 figures, 4 spec tables.
  - **`SSM2164`, `MAT02`** (mã ngừng sản xuất): `"is not in this collection"` (xác định rõ giới hạn phạm vi).
- **Cảnh báo trung thực (trích nguyên văn từ tool):** `"Digitized points are close approximations of the published plots... for higher accuracy, use get_figure to retrieve the original graph and digitize it directly."` (Thực tế `OP275` có vài ô trống ở `series 1`, trong khi `AD797` rất sạch.)
- **Phán quyết cho Bộ Kit:** **ADOPT làm nguồn S0/S2 ưu tiên cho mọi IC/BJT thuộc họ ADI/LT/Maxim.**

---

## 3. Bộ Arsenal Độc Lập Cho Bộ Kit (Khép 12 Dòng `exhausted = no` Trong `coverage.tsv`)

| Dòng `coverage.tsv` | Công cụ / Kho dữ liệu (đã xác minh) | Giấy phép / Hoạt động | Giá trị cấp Bộ Kit (dùng cho mọi gear sau này) | Phán quyết |
|---|---|---|---|---|
| `S0` & `all MCP` | **`@ADI Datasheet Intelligence`** (tested live) | Built-in MCP (`15,685` parts) | Trả CSV đặc tuyến + spec + PNG gốc cho toàn bộ họ ADI/LT/Maxim (`AD797`, `OP275`, `MAT12`, `LT1028`, `SSM2019`). | **ADOPT (S0/S2)** |
| `S0` & `all MCP` | **[Averyy/pcbparts-mcp](https://github.com/Averyy/pcbparts-mcp)** | License `ĐOÁN`, 169★, `2026-12-23` | **657.601 linh kiện** (JLCPCB/Mouser/DigiKey), tự host ~160 MB, tra datasheet/tồn kho thật. | **ADOPT (Option S0)** |
| `S0` & `all MCP` | **[JPMarhefka/Partuno](https://github.com/JPMarhefka/Partuno)** | `Apache-2.0`, 9★, `2026-09-02` | `uvx --from 'partuno==4.0.1' partuno-mcp` (DigiKey+Mouser), **giữ 3 trạng thái `meets`/`does_not_meet`/`unknown`** khớp tuyệt đối luật `ĐOÁN` của GMK. | **ADOPT (Option S0)** |
| `S0` & `S1` (Papers) | **[blazickjp/arxiv-mcp-server](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fblazickjp%2Farxiv-mcp-server)** & **[smaniches/semantic-scholar-mcp](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fsmaniches%2Fsemantic-scholar-mcp)** | License `ĐOÁN`, 3.356★ (`2026-12-11`) / 34★ (`2026-12-08`) | Đọc trực tiếp LaTeX gốc trên arXiv + đồ thị trích dẫn (citation graph) để hop bài báo DSP/WDF/opto/biến áp. | **OPTION (S0/S1)** |
| `S0` & `S2` (SPICE) | **[KiCad-Spice-Library](https://github.com/kicad-spice-library/KiCad-Spice-Library)** + **[ngspice modelparams](https://ngspice.sourceforge.io/modelparams.html)** + **[circuit-codex](https://github.com/TheAnalogMaker/circuit-codex)** | `GPL-3.0` scripts / `CC0` tubes | Kho offline **50.093** + **34.409** model SPICE + model đèn Koren clean-room `CC0` fit từ RCA RC-19. | **ADOPT (Kho offline S0/S2)** |
| `S2` (Biến áp B-H) | **[Zubax/jafit](https://github.com/Zubax/jafit)** | License `ĐOÁN`, Python, `2026-07-22` | CLI không giao diện fit tham số **Jiles-Atherton** từ CSV `B(H)` (hỗ trợ cả `trace_image.py` lấy điểm từ đồ thị). | **THỬ NGHIỆM (S2 Biến áp)** |
| `S2` (Digitizer CLI) | **[WebPlotDigitizer](https://github.com/automeris-io/WebPlotDigitizer)** (`v5.5.1`) | License `ĐOÁN`, 3.207★, `2026-12-20` | Có `scripts/digitize/cli.js` chạy headless Chromium — không cần người dùng bấm chuột thủ công. | **OPTION (S2 CLI)** |
| `S5` (Headless VST3) | **[Spotify pedalboard](https://github.com/spotify/pedalboard)** (`v0.9.26`) | `GPL-3.0` (test-only), 6.598★, `2026-11-09` | Host VST3/AU headless trong Python trên **Win/Linux/macOS** (`pedalboard.load_plugin`, thả GIL chạy đa luồng), quét thông số tự động trong CI. | **ADOPT (S5 Test Harness)** |
| `S5` (Tâm âm học CI) | **[google/visqol](https://github.com/google/visqol)** + **[csteinmetz1/auraloss](https://github.com/csteinmetz1/auraloss)** + **[HSU-ANT/gstpeaq](https://github.com/HSU-ANT/gstpeaq)** | `Apache-2.0` (944★) / `ĐOÁN` (892★) / `GPL` (84★) | Thay thế hoàn toàn 1-ear listening gate thủ công: `auraloss` (`ESRLoss` + perceptual MR-STFT, không lệch codec), `visqol` (Audio 48 kHz CLI `--batch_input_csv`), `gstpeaq` (ITU-R BS.1387-1, lưu ý RMSE ~0.20–0.23). | **ADOPT (`auraloss` + `visqol` cho S5)** |
| `S5` (Audio CI Gate) | **[bellweather-audio-attest (`bpts`)](https://github.com/keithhetrick/bellweather-audio-attest)** | `Apache-2.0`, 0★, `2026-10-07` | CLI C++20 không cần JUCE (`bless`/`verify`/`compare`/`scan`), đo LUFS/true-peak/THD/H2-H3/aliasing/NaN + JSON + exit `0/1` Win/Linux/macOS. | **THỬ NGHIỆM (S5 CI)** |
| `S4` (RT-Safety & CI) | **[Tracktion/rtcheck](https://github.com/Tracktion/rtcheck)** + **[Mozilla-Actions/sccache-action](https://github.com/Mozilla-Actions/sccache-action)** | `GPL-3.0` (test-only) / `Apache-2.0` | `rtcheck` bắt malloc/mutex/syscall trong CTest Linux/macOS (`pluginval --rtcheck` trên macOS); `sccache` tăng tốc CI (Windows JUCE lưu ý cần `Ninja` + `/Z7` và lỗi kế thừa `juceaide`). | **OPTION (S4/S5 CI)** |
| `S4/S5` (Loại bỏ) | `Generous-Corp/pulp` (alpha 853 issue), `pipeworx-io/mcp-octopart` (sau Partuno) | `MIT` / `ĐOÁN` | Không migrate khỏi JUCE (chỉ tham khảo ý tưởng đo aliasing least-squares `<-100 dB` của `pulp`). | **ĐÓNG** |

---

## 4. Bốn Điểm Mở Khóa Kỹ Thuật Trực Tiếp Cho Milestone Đang Chạy

### Unlock 1 — M2 (`ngfit2` tắc Zener `2.4 V`): Thêm `NBV` + Đối Chứng `DI_BZX84C2V4`
- **Nguồn sơ cấp 1 (`ngspice-manual.pdf` Ch. 7, p. 136):** `NBV (NZ) | Breakdown Emission Coefficient | Default: N | Example: 1.2`.
- **Nguồn sơ cấp 2 (Diodes Inc. `DI_BZX84C2V4`, mirror [chiark `bzx55.mod`](https://www.chiark.greenend.org.uk/ucgi/~ijackson/git?p=trains.git;a=blob;f=spice/bzx55.mod;h=05da8eb8079a12b40311b42fc1f75818a127501e;hb=85ab4a3422f9797f18dd4607c878c0be8eada17c)):** Dùng subcircuit 2 diode `DF + DR` với nhánh ngược `N = 3.00`, `RS = 84.5 Ω` vì Zener `2.4 V` là Zener tunneling gối rất mềm.
- **Patch:** Thêm `NBV` (biên `[0.5, 20.0]`) vào `SPEC['zener']` trong `ngfit2.py` (ngspice hỗ trợ gốc); nếu Zener `< 3.3 V` vẫn lệch dưới gối, đối chiếu với subcircuit 2-diode `DF + DR`.

### Unlock 2 — Kit `#42` (`VDL_SAT_DSP_Base_1_0_0` thiếu `reset()`)
- `gearmodkit/VDL_SAT_DSP_Base_1_0_0/source/PluginProcessor.h` (`9ff5897e`) & `.cpp` (`0f5e7144`) thiếu `void reset() override` và guard `lastSr_` như `COMP` base (`kit#33`, `7f77286b`).
- Biến trạng thái cần xóa sạch đã kiểm trực tiếp: `DspCore.h` (`dry[128]`, `hpX/hpY/hpR`, `dp`, `upA/upB/dnA/dnB`), `RawBlocks.h` (`history[2][5][kRing]`, `tapIndex`, `pos`, `envelope`, `z1/z2`, `adaa`, `correction`, `cubicAdaa`, `cubicCorrection`), `Adaa.h`/`CubicAdaa.h` (`x1/x2/D1/F2x1`, `h1/h2`), `Transport.h` (`va/vb/pa/pb`, smoothers).

### Unlock 3 — M1 `#8` (`Rude Tube` Windows CI)
- `rude_tube_proj_src/dsp/CMakeLists.txt` (`dad9a094`) đã có sẵn trong repo; nhân bản job `ts500-windows` trong `.github/workflows/ci.yml` (`windows-2022` + cache JUCE + `pluginval.exe --strictness-level 10`) thành `rude-tube-windows`.

### Unlock 4 — Chốt Phần Cứng M4 (`#34b`, `#36`, `#31`) & M3 (`#9`)
- **`#34b` (`T2_SAT`):** Đồng thuận giữ `0.0288539` làm **TRẦN** (`65c69250`); khớp thêm với `AML-16-018` (`VTB1148` `20 Hz < 0.3%`) và `Marinair LO1166` (`+31.4 dBu @ 20 Hz 1% THD`).
- **`#36` (`V(BR)EBO`):** Datasheet sàn `5.0 V`, cộng đồng đo `7–9 V`, không có bảng lab chuẩn cho `BC550C`/`2N6488` (`ĐOÁN`) → sweep `5 / 6 / 9 V` là chuẩn.
- **`#31` (`TONE3000`):** 5 capture ESR `0.0002–0.001`: [PreQ-73 #5999](https://tone3000.com/tones/neve-1073-preamp-clone-5999), [Petroglyph 1073 #21689](https://tone3000.com/tones/neve-1073-clone-warm-21689), [1073 LB #79572](https://tone3000.com/tones/79572), [Culture Vulture Super 15 #45472](https://www.tone3000.com/tones/culture-vulture-super-15-valve-distortion-45472), [REDD.47 #5935](https://www.google.com/search?q=https%3A%2F%2Ftone3000.com%2Ftones%2Fchandler-limited-redd47-gain-34-5935). API **không cấp WAV dry/wet** → chạy tín hiệu test của mình qua file `.nam` A2 (`T3K` license).
- **`#9` (`TS500 T2`):** Forum xác nhận hãng **OEP**, mã linh kiện cụ thể không công khai (`ĐOÁN`).