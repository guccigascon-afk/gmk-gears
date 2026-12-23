# Gear Mod Kit (`0.16.31`) — Đề Xuất Hợp Nhất V2 + V3 (Chế Độ Personal-Only)

**Trạng thái:** Bản đề xuất hợp nhất (V2 + phần bổ sung V1 + Vòng 3 + mở khóa Personal-Only) gửi dev theo đúng tinh thần bảng thử nghiệm `TOOLS.md` (**không** mở lộ trình P0–P4, **không** đụng repo).
**Ghi chú quan trọng gửi Claude về bản quyền:** Bộ kit GMK và các plugin VST3 build từ kit này **chỉ phục vụ sử dụng cá nhân trong DAW (KHÔNG bán, KHÔNG phân phối binary ra ngoài — nếu có bán thương mại thì chỉ bán Nebula plugin riêng)**. Vì `GPL`, `LGPL`, `AGPL` và dual-license (`GPL/Commercial`) chỉ kích hoạt nghĩa vụ khi phân phối/bán hoặc chạy dịch vụ mạng, **gỡ bỏ hoàn toàn tường lửa bản quyền `GPL`/`LGPL`/`AGPL` cho cả C++ runtime VST3 lẫn `import` trực tiếp trong `gmk.py`**. Chỉ giữ 2 nguyên tắc: *(1) repo không có file `LICENSE` (All Rights Reserved) thì vẫn tự cài lại công thức toán cho sạch; (2) nếu sau này đổi ý muốn phát hành binary VST3 ra ngoài thì mới cần tách hoặc mở mã phần GPL.*

**Cập nhật từ kết quả thử nghiệm V2 của dev (đã đồng bộ để không đề xuất trùng):**
* **Đang thử (giữ & bổ trợ thêm bên dưới):** `DawDreamer` + `RTSan` (soi 2 lỗi thật: tiếng khác nhau khi đổi kích thước block và 1 lần giải phóng bộ nhớ trong audio thread), `OpenMagnetics` + `pyjam` (biến áp), `lcapy`, `Hypothesis`, `pyloudnorm`, và fit `EF86` theo cả gain tầng.
* **Đã thử, không có lợi (CHỐT LOẠI, không đề xuất lại):** `SymPy` (`77,2` vs `76,4 ns`, không giảm CPU), `lmfit` (ra cùng kết quả với kit), `Eigen` (giải ma trận nhỏ chậm hơn **13 lần** so với kernel hiện tại của kit → loại luôn cả nhánh thử thư viện ma trận chung như `Fastor` cho ma trận nhỏ trừ khi có lý do riêng).
* **Đã loại từ V1:** Không viết lại bộ số hóa đồ thị (WPD đã đạt trung vị `0,13–0,18%`), không nhắc bẫy `1M` hay đảo chân, không thêm `pluginval` (CI đã chạy mức 10), và không đưa tool vượt chặn 403.

**Nguyên tắc bằng chứng:** Mọi thông số, bài báo, bản quyền, lỗi GitHub và cơ chế đều trích từ nguồn sơ cấp mở trực tiếp (repo/LICENSE/issue/docs/paper, cập nhật `2026-12-24`). Chi tiết chưa mở được nguồn sơ cấp đều gắn nhãn **`ĐOÁN`**.

---

## 1. Mở Khóa "Work Smart, Not Hard" Ở Chế Độ Personal-Only (Từng Bị Chặn Vì Bản Quyền)

Khi bỏ tường lửa thương mại, các công cụ sau được phép **nhúng thẳng vào C++ VST3 cá nhân** hoặc **`import` trực tiếp vào `gmk.py`** (không cần bọc subprocess/CLI):

| Công cụ / Nguồn | Bản quyền gốc (đã kiểm `LICENSE`) | Trước đây bị chặn | Giá trị thực chiến ngay cho GMK Personal-Only | Bẫy kỹ thuật VẪN PHẢI TRÁNH |
| :--- | :--- | :--- | :--- | :--- |
| [**jatinchowdhury18/AnalogTapeModel**](https://github.com/jatinchowdhury18/AnalogTapeModel) | `GPL-3.0` | Cấm copy vào plugin | **Mở khóa lớn nhất cho biến áp (`rude_tube`, `TS500`):** Lấy thẳng bộ giải từ trễ Jiles-Atherton C++ đã thực chiến của Jatin (RK2/RK4/STN/Newton + phân số liên tục Lambert cho `coth` + khớp `chowdsp_wdf`), khỏi tự vật lộn ổn định solver tại điểm đảo chiều vòng từ trễ. | JA tĩnh **không có dòng xoáy** (bắt buộc ghép thêm `Rcore` ngoài) và sinh hài lẻ `> −60 dB` trải khắp dải nghe (Jatin phải dùng **32× OS** mới đạt `−72 dB`). |
| [**Chowdhury-DSP/chowdsp_utils**](https://github.com/Chowdhury-DSP/chowdsp_utils) (386★ / Dec 2026) | Nhánh `filters`/`waveshapers`/`dsp_utils`/`compressor`/`eq` là `GPL-3.0` | Chỉ dám dùng `buffers`/`math`/`simd` | Dùng trọn bộ module DSP JUCE/SIMD (ADAA waveshapers, SVF/multi-mode filters, oversampling, compressor, EQ) thẳng trong VST3 cá nhân. | Kiểm tương thích CMake/JUCE 8 trước khi kéo cả cụm. |
| [**kfrlib/kfr**](https://github.com/kfrlib/kfr) | Dual `GPLv2+` / Commercial (`README.md` HTTP 206) | Cấm link vào VST3 | Link trực tiếp dưới nhánh `GPLv2+` dùng cá nhân: SIMD DSP, FFT/DFT, FIR/IIR, resampler tốc độ rất cao (KFR 6 hỗ trợ C++17; KFR 7 yêu cầu C++20) — có thể thu hẹp khoảng cách 6–19% của Highway mà khỏi viết intrinsics. | KFR 7 ép C++20; kiểm ABI/thời gian build trên Windows MSVC. |
| [**cmajor-lang/cmajor**](https://github.com/cmajor-lang/cmajor) | Dual `GPLv3+` / Commercial (`LICENSE.md` HTTP 206) | Cấm nhúng engine | Prototype hoặc nhúng JIT Cmajor để thử nhanh topology DSP nếu muốn. | Chỉ dùng khi cần thử nghiệm nhanh, không cần thiết nếu C++ kit đã đủ nhanh. |
| [**dpiparo/vdt**](https://github.com/dpiparo/vdt) · [**chirlu/soxr**](https://github.com/chirlu/soxr) · [**stevengj/nlopt**](https://github.com/stevengj/nlopt) · [**ceres-solver**](https://github.com/ceres-solver/ceres-solver) | `LGPL-3.0` · `LGPL-2.1` · `LGPL-2.1+` · `BSD-3` + SuiteSparse `GPL` | Cấm link tĩnh / phải build bỏ `luksan/` & SuiteSparse | Link tĩnh thoải mái: `vdt` cho `exp`/`log`/`tanh` vector nhanh; `soxr` cho SRC chuẩn cao; cài `nlopt` pip wheel mặc định; bật đủ SuiteSparse trong `ceres-solver` (4,628★) để fit phi tuyến C++ nhanh. | `r8brain-free-src` (`MIT`) vẫn là lựa chọn SRC rất sạch nếu muốn tránh phụ thuộc ngoài. |
| [**Alec-Wright/CoreAudioML**](https://github.com/Alec-Wright/CoreAudioML) (81★) & [**Automated-GuitarAmpModelling**](https://github.com/Alec-Wright/Automated-GuitarAmpModelling) (164★) | `GPL-3.0` | Chỉ giới hạn tham khảo | Dùng ngay làm khung train PyTorch cho mô hình bù phi tuyến GRU/LSTM (`T4B`/`VTL5C3`/biến áp) rồi xuất trọng số chạy bằng `RTNeural` (`BSD-3-Clause`, 865★). | Riêng `Alec-Wright/GreyBoxDRC` (33★) **không có file `LICENSE`** (HTTP 404) → tự cài lại từ công thức bài báo `DAFx20in22 Paper 35` (`CC-BY 4.0`). |
| **Các gói Python `GPL`/`LGPL`/`AGPL`** (`lcapy`, `DawDreamer`, `spicelib`, `jafit`, `PyMuPDF`/`pymupdf4llm`, `DocLayout-YOLO`, `essentia`, `ltspice-llm`, `ltspice-mcp-addon`, `analog-canvas`, `OpenDigitizer`) | `GPL-3.0` / `LGPL-2.1` / `AGPL-3.0` | Phải tách ngoài tiến trình | **`import` trực tiếp vào `gmk.py`** (như `lcapy` và `DawDreamer` dev đang thử), hoặc port thẳng rule lint mạch từ `ltspice-llm` / `ltspice-mcp-addon` vào `audit_netlist.py`. | `essentia` build C++ nặng (chỉ dùng nếu thật cần); `jafit` chạy rất lâu (vài giờ–ngày). |
| **Freeware & Model cộng đồng** (`marker` weights `<5M USD`, `ExtractModel 4` / `uTracerJS`, thư viện đèn Koren/Duncan) | Freeware / RAIL-M `<5M USD` / không ghi OSS | Tránh dính điều khoản thương mại | Dùng tự do cho máy cá nhân để tách bảng PDF hoặc lấy điểm khởi đầu model đèn. | Model đèn cũ hay sai vật lý / nổ `ngspice-46+` → **bắt buộc** qua `sanitize_tube_subckt()` và `curve-check`. |

---

## 2. Hỗ Trợ Trực Tiếp Các Mũi Đang Thử Của Dev (`DawDreamer` + `RTSan`, Biến Áp, `EF86` + Opto)

### 2.1. Bắt 2 Lỗi Đang Điều Tra: Khác Tiếng Khi Đổi Block Size & Giải Phóng Bộ Nhớ Trong Audio Thread

* **Bổ trợ cho `DawDreamer` (1,393★, `GPL-3.0`) & `RTSan` (`Apache-2.0 WITH LLVM-exception`):**
  * **Bẫy `DawDreamer` cần nhớ khi chạy script:** Phải `import dawdreamer` **trước** JAX/LLVM (tránh segfault); sau `set_parameter()` cần render đoạn mồi ngắn để smoothing ổn định (issue `#200`). *(Tuyệt đối không đổi sang `spotify/pedalboard`: dính 2 lỗi chí mạng `#535` ra toàn `0.0` khi không gọi `setPlayHead` và `#539` tự làm hỏng trạng thái khi đổi kích thước block.)*
  * **Lưu ý `RTSan`:** **Không hỗ trợ Windows** — bắt buộc chạy trên Linux CI hoặc `docker pull realtimesanitizer/rtsan-clang`, gắn `[[clang::nonblocking]]` vào `processBlock` để tóm đúng stack trace của lệnh `free`/`delete` lúc đang xử lý âm thanh.
  * **Bắt lỗi đổi block size tự động:** Dùng **`Catch2`** (21,656★, `BSL-1.0`) + **`RapidCheck`** (1,122★, `BSD-2-Clause`) hoặc **`dsp-props`** (`clement-basdevant/dsp-props`, `ĐOÁN` license/sao) sinh chuỗi kích thước block ngẫu nhiên (`1`, `13`, `64`, `513` samples) và kiểm tra bất biến đầu ra khớp tuyệt đối (sai số `< 1e-6`) với render liền mạch 1 block lớn — kèm shrink tự động ra đúng chuỗi block nhỏ nhất gây lệch tiếng.
  * **Soi timeline audio thread vs UI:** **`sudara/melatonin_perfetto`** (73★, `MIT`) + **`google/perfetto`** (6,986★, `Apache-2.0`) hoặc **`wolfpld/tracy`** (17,325★, `BSD-3-Clause`) ghi trace mức nanosecond ngay trong JUCE VST3 để thấy rõ frame nào gọi cấp phát/giải phóng hay đụng lock. *(Tắt macro profiler ở bản dùng nghe thật; tính lock-free trên Windows của `melatonin_perfetto`: **`ĐOÁN`**.)*

### 2.2. Biến Áp (`rude_tube`, `TS500`): Bổ Trợ Cho `OpenMagnetics` + `pyjam`

* **Hiện trạng nguồn hãng đã xác minh:** Jensen (`jensen-transformers.com`) chỉ còn OEM, không còn link tải SPICE/`AS021`/`AS024`; Carnhill có `Lp`/`Cw`/`LL` trên mã xung (`PT10`), chưa xác minh bảng cho dòng audio `VTB`, Lundahl, Sowter, Cinemag, Edcor, UTC (**`ĐOÁN`**); chưa có kho CSV B-H mở cho thép M6 / Permalloy 80% Ni (**`ĐOÁN`**).
* **Đường tắt không cần file B-H hãng (DAFx / JAES):**
  1. **Najnudel, Hélie, Roze, Müller (JAES 2021, [PDF `hal-03327510`](https://hal.science/hal-03327510/file/main.pdf)):** Mô hình **gyrator-capacitor PHS lõi Ising** chỉ cần **3 trạng thái / 5 tham số** (2 trạng thái khi đẳng nhiệt). Mẹo đo không phá hủy (Mục 4): mắc nối tiếp cuộn với điện trở $R = 100\,\Omega$, phát sine, đo $v_{out}$, tích phân từ thông $\Phi_L(t) = \int v_{out}\,d\tau$, tính $i_L = (v_{in}-v_{out})/R$ rồi least-squares fit thẳng 5 tham số — không cần xin file B-H hãng. *(Hạn chế: chưa tách dòng xoáy hay điện dung ký sinh $C_w$.)*
  2. **Mạch tuyến tính rút gọn từ 2 phép đo:** Từ $L_p$ (hở mạch), $L_{sc}$ (ngắn mạch) và $f_r$ (tự cộng hưởng) → $k = \sqrt{1 - L_{sc}/L_p}$, $L_{\text{leak}} = L_p(1-k^2)$, $C_w = \frac{1}{(2\pi f_r)^2 L}$ ([passive-components.eu](https://passive-components.eu/transformer-calculation-losses-parasitives-and-applications/)).
  3. **Holters & Zölzer ([DAFx-16 PDF](https://dafx16.vut.cz/dafxpapers/08-DAFx-16_paper_10-PN.pdf)):** Tách phương trình tuyến tính và phi tuyến $M_v v + M_i i + M_x x + M_{\dot{x}}\dot{x} + M_q q = u$ (trạng thái $x=[H, M]^T$) và kẹp thành phần bất thuận nghịch về 0 khi $M - M_{an}$ ngược dấu $\delta$.
  4. **Lưu ý cho `OpenMagnetics/MKF` (41★, `MIT`) & `MAS` (`Apache-2.0`):** Gốc làm cho biến áp nguồn xung (ferrite `N87`/`3C95`), không có sẵn DB thép lá M6 / Permalloy (`ĐOÁN` khả năng nạp vật liệu tùy chỉnh qua `MAS` không cần vá engine).
  5. **Nếu `pyjam` quá đơn giản còn `jafit` quá chậm:** Xem thêm `RomanSzewczykC/JAmodel_Python` (1★, `ĐOÁN` license), `scikit-rf` (`BSD-3-Clause`, 986★) cho mạng 2-cửa/S-parameter, và **lấy thẳng C++ JA solver từ `AnalogTapeModel`** (Mục 1).

### 2.3. Fit `EF86` Theo Cả Gain Tầng & Grey-Box Cho Opto (`T4B`/`VTL5C3`) / Vari-Mu

* **Tối ưu đa mục tiêu `DC Ia + AC gain (.ac) + THD` (thay cho `lmfit` đã loại):**
  * [**optuna/optuna**](https://github.com/optuna/optuna) (v`5.1.0`, 15.3k★, `MIT`): Tối ưu đa mục tiêu Pareto (`TPE`/`NSGA-II`/`CMA-ES`) chạy song song đa worker SQLite trên batch `ngspice` 0,01s; thêm luật chọn cứng (ví dụ ưu tiên sai số gain AC $\le \pm 0,5$ dB trong tập có `Ia` $\le 5\%$).
  * [**facebookresearch/nevergrad**](https://github.com/facebookresearch/nevergrad) (v`1.0.12`, 4.3k★, `MIT`): Chịu lỗi cực tốt khi `ngspice` không hội tụ (trả penalty); chỉ dùng cho hàm mất mát gộp đơn mục tiêu (API đa mục tiêu đang WIP).
  * [**gdsfactory/circulax**](https://github.com/gdsfactory/circulax) (v`0.2.7`, 67★, `Apache-2.0`): Mô phỏng mạch khả vi trên JAX (`jax.grad`), cần `jax_enable_x64=True` và tự viết phương trình Koren/Dempwolf bằng JAX — chỉ hợp làm nhánh thử nghiệm tốc độ cao, không thay `ngspice`.
* **Công thức Grey-Box siêu nhẹ cho `T4B`/`VTL5C3` / tầng màu đèn (`EF86`):**
  * **[DAFx20in22 Paper 35 — LA-2A](https://dafx2020.mdw.ac.at/proceedings/papers/DAFx20in22_paper_35.pdf) (`CC-BY 4.0`):** Giữ cấu trúc 3 khối giải thích được (hard-knee + detector 1-pole switching + tầng make-up **GRU cực nhỏ cỡ 4 không gắn núm điều khiển** chỉ để học màu đèn/biến áp). **Số đo Bảng 1:** Baseline GRU `H=32` tốn **9,697 ops/sample** (ESR unseen `0.020`), còn **Model 5 (GRU-4)** chỉ tốn **528 ops/sample (< 5,5%!)** mà ESR unseen vẫn đạt **`0.028`**.
  * **Runtime nhúng VST3:** [**jatinchowdhury18/RTNeural**](https://github.com/jatinchowdhury18/RTNeural) (865★, `BSD-3-Clause`) hoặc [**sdatkinson/NeuralAmpModelerCore**](https://github.com/sdatkinson/NeuralAmpModelerCore) (1,042★, `MIT`); train bằng `CoreAudioML` (`GPL-3.0`).
  * **Thông số sơ cấp `VTL5C3`** ([PerkinElmer VACTROLS Handbook](http://denethor.wlu.ca/pc300/optoisolators/analogoptoisolatorintroduction.pdf)): vật liệu Type 3, dải động **75 dB**, điện trở tối **10 MΩ**, điện dung ký sinh **~3,0 pF**, attack 2,5–10 ms, release chậm hơn tới 100×, tỷ lệ lịch sử ánh sáng `RLH/RDH` = 1,10–1,50×, méo `< -80 dB` dưới 0,5 V.

---

## 3. Tối Ưu CPU Quanh Google Highway, ADAA, LUT & Kho Báu C++ Bị Sót

### 3.1. Thu Hẹp Khoảng Cách 6–19% Của Google Highway (Không Dùng `SymPy` Hay `Eigen`)

Đối chiếu [`g3doc/quick_reference.md`](https://github.com/google/highway/blob/master/g3doc/quick_reference.md) và [`hwy/contrib/math/math-inl.h`](https://github.com/google/highway/blob/master/hwy/contrib/math/math-inl.h):
1. **Thay `Exp`/`Tanh`/`Log` 1-ULP của Highway bằng đa thức minimax bậc thấp:** `hwy/contrib/math` tính `Exp` tới Max Error = **1 ULP** trên toàn dải `float32[-FLT_MAX, +104]` — quá thừa cho vòng Newton audio (~−100 dB / 2–4 ULP). Thay bằng hệ số từ [**Chowdhury-DSP/math_approx**](https://github.com/Chowdhury-DSP/math_approx) (41★, `BSD-3-Clause`, có sẵn **Wright-Omega** cho diode), [**samhocevar/lolremez**](https://github.com/samhocevar/lolremez) (470★, `WTFPL`), [Sollya](https://www.google.com/search?q=https%3A%2F%2Fwww.sollya.org%2F) (`fpminimax()` trên lưới IEEE-754) hoặc **`vdt`** (`LGPL-3.0`, đã mở khóa). *(Chênh lệch chu kỳ trên binary GMK: **`ĐOÁN`**, đo bằng `llvm-mca` + `nanobench`.)*
2. **Chi phí `HWY_DYNAMIC_DISPATCH`:** Chỉ dispatch **1 lần cho cả audio block** (hoặc cache `HWY_DYNAMIC_POINTER`), không dispatch theo sample; nếu build cố định máy cá nhân (AVX2/NEON), bật **`HWY_COMPILE_ONLY_STATIC`** để triệt tiêu toàn bộ overhead.
3. **Xung đột cờ `-mavx2`/`-march`:** Gây lỗi với dynamic dispatch (issue `#1460`, `#1570`, `#1707`) → dùng `HWY_SKIP_NON_BEST_BASELINE` hoặc `HWY_COMPILE_ONLY_STATIC`.
4. **Căn lề, FMA & Denormals:** Dùng `Load`/`Store` căn lề (vòng ít phép tính chậm hơn ~1,5× khi không căn lề), dùng `MulAdd`/`NegMulAdd` (tránh `*Sub` chậm trên ARM), gắn `HWY_RESTRICT`, cấm `ExtractLane`/`InsertLane` trong vòng nóng x86, và luôn bật FTZ/DAZ đầu block (`juce::ScopedNoDenormals`).

### 3.2. Thực Chứng LUT vs Đa Thức & Ba Bẫy ADAA Cần Tránh

* **LUT vs Đa thức ([Chowdhury, Jun 2025](https://jatinchowdhury18.medium.com/lookup-tables-are-bad-approximators-6e4a712b912e)):** Benchmark 10M mẫu `sin(x)` sai số `2e-5` (Ryzen 7): `std::sin` **18,92 s** (ramp) / **44,74 s** (random); **đa thức Chebyshev bậc 7 (`math_approx`) = 5,16 s / 4,44 s**; LUT 320k không nội suy tràn cache **9,60 s / 8,92 s**; LUT 500 phần tử nội suy tuyến tính **16,95 s / 16,22 s**. Trên SIMD (SSE2/NEON), **đa thức thắng LUT > 2×** (8,52 s vs 18,97–25,76 s) vì tránh gather/scatter → **ưu tiên đa thức minimax thay vì LUT 1D trong vòng nóng GMK**.
* **Ba bẫy ADAA đã kiểm chứng:**
  1. **[KVR DSP t=600521](https://www.kvraudio.com/forum/viewtopic.php?t=600521) (Tone2):** **CẤM dùng ADAA bậc ≥ 2 trên `float32`** (gây tiếng lách tách ở đầu vào tần số thấp).
  2. **`mystran` (KVR DSP `t=600521`):** Mẹo chia không rẽ nhánh an toàn SIMD: `((F(x1) - F(x0) + k*f((x1+x0)/2)) / (x1 - x0 + k))` với `k = copysign(eps, x1 - x0)`.
  3. **[Holters DAFx-19](https://www.hsu-hh.de/ant/wp-content/uploads/sites/699/2020/10/DAFx2019_paper_4.pdf):** Áp ADAA **chỉ ở đầu ra** của mạch có trạng thái gần như **không giảm aliasing** — phải áp vào cả phương trình cập nhật trạng thái và chỉnh tần số lấy mẫu hiệu dụng $\tilde{f}_s = \frac{2}{3} f_s$. *(Với RNN: **[DAFx25 Paper 72](https://dafx25.dii.univpm.it/wp-content/uploads/2025/07/DAFx25_paper_72.pdf)** — ADAA bậc 1 + 3× OS tăng ~20 dB SNRA cho GRU / ~30 dB cho LSTM, cần `double` $\varepsilon=10^{-3}$.)*

### 3.3. Bảng Thư Viện C++ DSP, Profiling & Kiểm Chứng Đáng Dùng Nhất

| Công cụ | Stars / Cập nhật | Bản quyền | Vai trò nhanh cho GMK | Bẫy / Ghi chú |
| :--- | :--- | :--- | :--- | :--- |
| **`llvm-mca`** + [**martinus/nanobench**](https://github.com/martinus/nanobench) | LLVM · 1,763★ (Dec 2026) | `Apache-2.0` · `MIT` | `llvm-mca` đo IPC/port pressure với **0% nhiễu OS/CI**; `nanobench` (1 header) đo cycles/op thực tế trên máy thật. | `llvm-mca` mặc định `-noalias=true`, không mô phỏng cache miss → luôn ghép đôi với `nanobench`. |
| [**andreas-abel/uiCA**](https://github.com/andreas-abel/uiCA) & [**simonlindholm/asm-differ**](https://github.com/simonlindholm/asm-differ) | 373★ (2024) · 186★ (2026) | `AGPL-3.0` · `Unlicense` | `uiCA` mô phỏng thông lượng x86-64 chính xác hơn `llvm-mca`; `asm-differ` so assembly trước/sau tối ưu bắt spill/branch lạ. | `uiCA` **chỉ Intel x86-64** (không ARM64/Apple Silicon). |
| [**unevens/hiir**](https://github.com/unevens/hiir) (HIIR v1.30) | Mirror v1.30 | `WTFPL` | Bộ lọc polyphase IIR oversampling 2× (nối tầng 4×/8×/16×) + Hilbert có sẵn SSE2/AVX/AVX-512/NEON (`float` & `double`). | Bậc lọc cố định lúc compile; cần căn lề 16/32/64B; tránh lỗi stack alignment AVX trên GCC MinGW `#54412`. |
| [**Tracktion/choc**](https://github.com/Tracktion/choc) · [**Signalsmith-Audio/dsp**](https://github.com/Signalsmith-Audio/dsp) & [**linear**](https://github.com/Signalsmith-Audio/linear) | 870★ · 293★ · 35★ | `ISC` · `MIT` · `MIT` | Header-only cực gọn: `choc` (audio containers/JSON không kéo JUCE), `Signalsmith/dsp` (`fft`, `filters`, `delay`, `curves`), `linear` (đại số tuyến tính/FFT mới 2025). | `linear` còn mới (35★) → kiểm API trước khi phụ thuộc sâu. |
| [**marton78/pffft**](https://github.com/marton78/pffft) · [**avaneev/r8brain-free-src**](https://github.com/avaneev/r8brain-free-src) · [**HiFi-LoFi/FFTConvolver**](https://github.com/HiFi-LoFi/FFTConvolver) | 401★ · 772★ · 377★ | `BSD-like` · `MIT` · `MIT` | `pffft` (FFT SIMD hỗ trợ `double`), `r8brain` (SRC chất lượng cao cho null-test offline), `FFTConvolver` (tích chập IR phân vùng cho biến áp). | Tránh `AudioFFT` (cũ 2017) & `drowaudio` (cũ 2023). |
| [**boostorg/multiprecision**](https://github.com/boostorg/multiprecision) | 269★ (Dec 2026) | `BSL-1.0` | `cpp_bin_float_50`/`quad` làm oracle kiểm sai số Newton-Raphson & đa thức Remez trong CI. | Khởi tạo từ literal `double` bị cắt ở 17 chữ số (phải truyền chuỗi thập phân); **cấm** đưa vào audio thread. |
| [**sudara/pamplejuce**](https://github.com/sudara/pamplejuce) & [**melatonin_test_helpers**](https://github.com/sudara/melatonin_test_helpers) | 788★ · 18★ | `MIT` | Mẫu CI GitHub Actions JUCE 8 + CMake + Catch2 + Pluginval + matcher Catch2 cho `AudioBlock`. | Tham khảo cấu trúc CI/test. |
| [**osqp**](https://github.com/osqp/osqp) · [**simdjson**](https://github.com/simdjson/simdjson) · [**csteinmetz1/auraloss**](https://github.com/csteinmetz1/auraloss) | 2,250★ · 24,914★ · 892★ | `Apache-2.0` | `osqp` (QP lồi), `simdjson` (nạp nhanh JSON hiệu chuẩn lớn ngoài audio thread), `auraloss` (`MR-STFT`/ESR cho `ear.py` nếu máy có PyTorch). | Loại `visqol` (không có wheel, build Bazel lỗi Ubuntu 24.04 `#136`) và `GstPEAQ`. |
| [**AFL++**](https://github.com/AFLplusplus/AFLplusplus) & [**LibAFL**](https://github.com/AFLplusplus/LibAFL) | 6,967★ · 2,713★ | `AGPL-3.0` · `ĐOÁN` | Fuzzing `processBlock`, setter tham số, nạp preset (NaN/Inf/denormal). | `AFL++` ưu tiên Linux; trên Windows dùng `LibAFL` hoặc `libFuzzer`. |
| **Theo dõi thêm:** [**DAFx26 Paper 23 — `wdf_compiler`**](https://dafx26.mit.edu/assets/papers/DAFx26_paper_23.pdf) | Paper 2026 | `MIT` | Sinh code C++/Rust WDF tĩnh giảm **> 75% lệnh và > 50% chu kỳ** trên diode clipper (M1: `35,08 ns/sample` vs `chowdsp_wdf` `41,05 ns`). | Compiler gốc viết bằng Jai chưa phát hành công khai. |

---

## 4. Trị Tận Gốc "Agent Làm Láo": 4 Chốt Cơ Khí + Bộ Skill & Tool Kiểm Toán

Thay vì dùng áp lực "bản thương mại" (vốn không chặn được LLM cắt góc), gắn trực tiếp 4 chốt cơ khí sau vào workflow Claude Code ([Claude Code Hooks Docs](https://code.claude.com/docs/en/hooks)):

1. **`PreToolUse` (`Edit|Write`) → Khóa thư mục test/golden (exit code `2`):** Chặn cứng builder agent sửa golden netlist, fixture chuẩn hoặc CI gate khi đang viết code sản phẩm (trả exit code `2` + lý do qua `stderr`). *(Lưu ý test đường dẫn shell trên Windows/WSL nếu không dùng Git Bash.)*
2. **`SessionStart` (`compact`) → Tự bơm lại ràng buộc bất biến:** Sau mỗi lần compact ngữ cảnh, in ra `stdout` danh sách lệnh gate & SHA-256 khóa để agent không tự "quên" luật.
3. **`Stop` Hook → Chạy kiểm định tất định có giới hạn lượt thử:** Tự chạy `gmk.py selftest` / test ảnh hưởng + `git diff --stat` soi có chạm vào file test không trước khi cho phép kết thúc lượt.
4. **Tách hẳn Context Builder vs Auditor:** Builder chạy **`obra/superpowers` `v7.1.0`** (`MIT`, 342,640★ — dùng **đường ngắn** cho fix 1–2 file để không đốt token); Auditor mở **session mới tinh** chỉ nhận `git diff`, commit message và log thực thi, chạy `adversarial-auditor` kết hợp **nhặt lẻ** từ [**trailofbits/skills**](https://github.com/trailofbits/skills) (9,108★, `CC-BY-SA-4.0`: chỉ lấy `dimensional-analysis`, `c-review`, `modern-cpp`, `mutation-testing`, `differential-review` — không cài cả 47 plugin) và mượn 2 ý `/guard` (chặn `rm -rf`/`git reset --hard`) + `/complexity-killer` từ [**garrytan/gstack**](https://github.com/garrytan/gstack) (145,495★, `MIT`).

**4 công cụ kiểm toán sơ cấp cho Auditor:**
* [**mull-project/mull**](https://github.com/mull-project/mull) (872★, `Apache-2.0`, `v0.40.0`): Mutation testing C++ trên LLVM cho unit-test DSP thuần. **Bẫy:** **Linux/macOS ONLY** (issue `#1039` Windows chưa xong); khóa chặt bản Clang/LLVM.
* [**boxed/mutmut**](https://github.com/boxed/mutmut) (1,660★, `BSD-3-Clause`, `v3.8.0`): Mutation testing Python cho `gmk.py` / parser / gate trên Ubuntu CI (giới hạn theo diff PR; Windows fallback `spawn` chậm hơn `fork`).
* [**google/bloaty**](https://github.com/google/bloaty) (5,590★, `Apache-2.0`): Đo phình dung lượng binary/template/LUT (`bloaty plugin.so -d symbols,compileunits`). **Bẫy:** Build từ `main` (đừng dùng tag `v1.1` từ 2020); Windows PE/COFF còn thử nghiệm (`#220`).
* [**free-audio/clap-validator**](https://github.com/free-audio/clap-validator) (114★, `MIT`, `v0.4.1`): Chỉ dùng nếu GMK xuất định dạng CLAP (`clap-validator fuzz -j4 -d10m30s`); bỏ qua nếu chỉ xuất VST3.

---

## 5. Đối Chiếu S1 (`SKiDL` vs `universal-netlist`) & Các Mục Ngách Sót Từ V1 (Đã Lọc)

* **`SKiDL` (`MIT`, 1,766★) vs `universal-netlist` (`Apache-2.0`, 89★):** Nằm ở 2 lớp khác nhau — `SKiDL` viết mạch bằng Python (mạch analog cổ hay vướng `lib_search_paths`, issue `#179`, discussion `#211`); `universal-netlist` đọc/soi đa chuẩn EDA (Altium/KiCad/Cadence/IPC-2581/ODB++). Với `.kicad_sch`, có thể chạy thêm **`kicad-cli sch erc --format json --severity-all --exit-code-violations`** (mã thoát `5` khi có lỗi). Kèm **`abicheck/abicheck`** (`ĐOÁN` sao/license) nếu cần kiểm ABI/symbol sau khi đổi compiler/Highway.
* **Tiện ích zero-install bổ sung từ V1:** (1) **Audio Measurement Parser (`scipy.signal`):** đọc thẳng `.wav` sweep/step và REW `.frd`/`.zma` xuất FRD/phase, THD, attack/release (ms) ra CSV chuẩn; (2) **Cache linh kiện cục bộ `~/.gmk_cache/` gắn SHA-256** để tái sử dụng gói datasheet/model đã qua `sources audit` + `curve-check`.
* **4 bẫy chọn tool cần tránh (V1):** (1) `BetterSPICE` bản hosted cắt 13/48 tool (bỏ vendor SPICE models & kiểm chéo `ngspice`); (2) LTspice 26.1+ `ltspice-mcp-bridge.exe` Windows-only gắn GUI; (3) `KiCAD-MCP-Server` nhánh Rust kế nhiệm `Konnect-EDA` đã đóng mã nguồn sau 1.0 → ghim nhánh MIT; (4) `spicelib` `SpiceEditor` không hỗ trợ tham số lệnh `K`, nguồn `B` chứa `=`, và `Q=...` (và Issue `#330`: `RawRead.get_axis()` ném `RuntimeError` ở chế độ lazy).
* **Danh sách repo ngách V1 (tra cứu nhanh khi cần):**
  * **WPD:** `marcocaggioni/pywebplotdigitizer` (3★, Pydantic đọc/ghi JSON project WPD, `ĐOÁN` license) · `bankh/OpenDigitizer` (fork OSS v5.3.0, `AGPL-3.0`).
  * **Amp / Tube / Vari-Mu:** `avabag01-ai/valveforge` (SPICE → C++/WASM real-time, `ĐOÁN`) · `rrMacKinnon/Electrona_uTracer` (ghép cặp vari-mu từ uTracer, `ĐOÁN`) · `Muhaarnox/AVT5229-TubeTester_GUI` (fit Dempwolf & Koren, `ĐOÁN`).
  * **BOM / SPICE / KiCad / PDF dự phòng:** `Partuno` (`Apache-2.0`, 9★) · `nexar-mcp` (13★, `ĐOÁN`) · `spicebridge` (54★, `GPL-3.0`) · `spicelib-mcp` (8★, `GPL-3.0`) · `mcp-ltspice-qucs` (6★, `AGPL-3.0`) · `HAbedini-qspice-mcp` (19★, `ĐOÁN`) · `rohaansch/netlist-parser` (6★, `ĐOÁN`) · `MKras/SpiceExtract` (1★, `ĐOÁN`) · `copper-kicad-mcp` (153★, `MIT`) · `kicad-mcp-pro` (320★, `AGPL-3.0`) · `kicad-pcb-workflow` (133★, `ĐOÁN`) · `pymupdf4llm` (85,2% vs Docling 80,4% F1 trên ExtractBench).

---

## 6. Sổ `ĐOÁN` Hợp Nhất (Chưa Mở Được Nguồn Sơ Cấp)

1. Mức giảm chu kỳ CPU thực tế khi thay `Exp`/`Tanh` 1-ULP của `google/highway` bằng đa thức Remez/Padé (`math_approx`/`lolremez`/`vdt`) trên kernel DK thật của GMK (cần đo bằng `llvm-mca` + `nanobench`); việc `hwy/base.h` có helper FTZ/DAZ ẩn hay không.
2. Dữ liệu `LL`/`Cw` công khai của Carnhill `VTB`, Lundahl, Sowter, Cinemag, Edcor, UTC; kho B-H mở cho thép M6 / Permalloy 80% Ni; khả năng nạp vật liệu tùy chỉnh vào `OpenMagnetics/MKF` không cần sửa engine.
3. Nguyên văn `COPYING.txt` của `faust`, `LICENSE.txt` của `marton78/pffft`, `SPDX` của `AFLplusplus/LibAFL`, `LICENSE`/sao của `dsp-props`, `abicheck`, `PrincetonUniversity/magnet` (code), và các repo ngách V1 gắn `ĐOÁN` ở Mục 5.
4. Hành vi lock-free trên audio thread Windows của `melatonin_perfetto`, chênh lệch tốc độ `mutmut` v3 `spawn` (Windows) vs `fork` (Linux), và độ chính xác PE/COFF PDB của `google/bloaty` trên VST3 MSVC.
5. Chi tiết repo `JNaj/jaes_ferromag`, số sao/issue live của `Chowdhury-DSP/wdf_compiler`, bài báo đầy đủ `de Paiva et al. (2011)`, và thread `GroupDIY`/`diyAudio` riêng cho `EF86` screen-grid droop.