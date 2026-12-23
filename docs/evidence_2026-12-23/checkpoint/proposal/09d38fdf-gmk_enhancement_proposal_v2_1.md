# Gear Mod Kit (`0.16.31`) — Đề Xuất Nâng Cấp Vòng 2: Work Smart, Not Hard (Bổ Sung Vào Bảng Tìm Tool)

**Trạng thái:** Bản đề xuất kỹ thuật Vòng 2 gửi dev — viết theo đúng cấu trúc bảng thử nghiệm công cụ đang chạy trong `TOOLS.md` (**không** mở lộ trình P0–P4, **không** đụng repo).
**Đã loại bỏ theo phản hồi Vòng 1 & đọc trực tiếp `TOOLS.md`:** Không đề xuất viết lại bộ số hóa đồ thị (WPD đã đạt trung vị 0,13–0,18%), không nhắc bẫy `1M` hay đảo chân theo thứ tự, không đề xuất thêm `pluginval` (CI đã chạy mức 10), và không đưa tool vượt chặn 403.

**Nguyên tắc bằng chứng:** Mọi thông số, bản quyền, lỗi GitHub và cơ chế đều trích từ nguồn sơ cấp mở trực tiếp (repo/LICENSE/issue/docs/paper, cập nhật `2026-12-24`). Mọi chi tiết chưa kiểm chứng sơ cấp đều gắn nhãn **`ĐOÁN`**.

## 1. Giải Nút Thắt #1: Biến Áp (`rude_tube` & `TS500`) + Fit Đa Mục Tiêu (Sửa Lỗi EF86 Trong `TOOLS.md`)

### 1.1. Biến Áp Audio (`rude_tube`, `TS500`) — Hiện Trạng Nguồn & Công Cụ Ngoài `jafit`

* **Thực tế nguồn hãng đã xác minh (để khỏi tốn thời gian tìm nguồn không tồn tại):**

  * **Jensen Transformers** ([jensen-transformers.com/transformers](https://www.jensen-transformers.com/transformers/)): Trang công khai hiện chỉ phục vụ OEM, không còn link tải SPICE model hay app note `AS021`/`AS024`.

  * **Carnhill** ([PT10.pdf](https://carnhill.co.uk/wp-content/uploads/2019/07/PT10.pdf)): Có công bố điện cảm rò & điện dung liên cuộn trên một số mã xung (ví dụ `PT10`: `Lp = 12 mH`, `Cw = 19 pF`, `LL_p = 115 µH`, `LL_s = 19 µH`), nhưng chưa xác minh bảng `LL`/`Cw` công khai cho dòng audio `VTB`, cũng như `Lundahl`, `Sowter`, `Cinemag`, `Edcor`, `UTC` (**`ĐOÁN`**).

  * **Kho B-H thép silic M6 / Permalloy 80% Ni mở:** Chưa tìm thấy kho CSV/TAB có giấy phép mở sạch (**`ĐOÁN`**).

* **Hướng "lười mà chuẩn" cho mạch tuyến tính + bão hòa lõi:**

  * Mạch tương đương tuyến tính rút gọn thẳng từ 2 phép đo (hoặc thông số datasheet): độ tự cảm hở mạch $L_p$ và ngắn mạch $L_{sc}$ cho hệ số ghép $k = \sqrt{1 - L_{sc}/L_p}$ và điện cảm rò $L_{\text{leak}} = L_p(1-k^2)$; tần số tự cộng hưởng $f_r$ cho điện dung cuộn $C_w = \frac{1}{(2\pi f_r)^2 L}$ ([passive-components.eu](https://passive-components.eu/transformer-calculation-losses-parasitives-and-applications/)).

  * **Lưu ý vật lý khi ghép `jafit`:** Mô hình Jiles-Atherton tĩnh không phụ thuộc tần số (không có dòng xoáy — [MDPI Electronics 2026, 15/5/1009](https://www.mdpi.com/2079-9292/15/5/1009)), nên trong dải audio **bắt buộc** ghép song song điện trở tổn hao lõi `Rcore` (hoặc nhánh eddy) ngoài lõi JA.

| Công cụ / Nguồn | Stars / Issues / Cập nhật | Bản quyền & Ranh giới | Giá trị thực chiến cho GMK | Bẫy / Giới hạn đã chứng minh | 
| ----- | ----- | ----- | ----- | ----- | 
| [**OpenMagnetics/MKF**](https://github.com/OpenMagnetics/MKF) & [**PyMKF**](https://github.com/OpenMagnetics/PyMKF) + [**MAS**](https://github.com/OpenMagnetics/MAS) | `MKF`: 41★ / 29 issues / Dec 2026 · `PyOpenMagnetics`: 15★ | **`MIT`** (`MKF`/`PyMKF`, vừa đổi từ BSD-4-Clause) · **`Apache-2.0`** (`MAS`) — **An toàn tích hợp** | Engine C++/Python tính tổn hao lõi (`iGSE`/`Steinmetz`/`Roshen`), điện dung cuộn Albach, điện cảm rò và **xuất thẳng SPICE `.subckt`**. `MAS` cung cấp JSON Schema SI chuẩn hóa để làm định dạng card biến áp sạch cho GMK. | Gốc làm cho biến áp nguồn xung (ferrite `N87`/`3C95`, powder core), không có sẵn DB thép lá audio M6 / Permalloy 80% Ni (`ĐOÁN` khả năng nạp vật liệu tùy chỉnh qua MAS không cần vá engine). | 
| [**PrincetonUniversity/magnet**](https://github.com/PrincetonUniversity/magnet) | Đang hoạt động (IEEE TPEL 2023) | Paper **`CC BY 4.0`** (code LICENSE: **`ĐOÁN`**) | Bộ dữ liệu đo tổn hao lõi lớn + công cụ phân tích/ML. | Trọng tâm ferrite tần số kHz–MHz, không thay được đo lõi audio 20 Hz–20 kHz. | 
| [**Chowdhury-DSP/chowdsp_wdf**](https://github.com/Chowdhury-DSP/chowdsp_wdf) vs [**AnalogTapeModel**](https://github.com/jatinchowdhury18/AnalogTapeModel) | `chowdsp_wdf`: 211★ / 1 issue / Dec 2026 | `chowdsp_wdf`: **`BSD-3-Clause`** (an toàn) · `AnalogTapeModel`: **`GPL-3.0`** (CẤM vendor!) | **Cảnh báo tách biệt:** `chowdsp_wdf` sạch bản quyền, nhưng bộ giải từ trễ Jiles-Atherton (RK2/RK4/STN/Newton) của Jatin nằm trong `AnalogTapeModel` mang **`GPL-3.0`** — chỉ đọc tham khảo toán học, tuyệt đối không copy vào plugin. | Nhầm bản quyền giữa 2 repo cùng tác giả sẽ nhiễm GPLv3. | 

### 1.2. Tối Ưu SPICE Đa Mục Tiêu — Vá Trực Tiếp Lỗi EF86 Trong `TOOLS.md`

Trong `TOOLS.md`, VTSpicer khớp `Ia` của EF86 tới trung vị 3,29% nhưng **gain AC tầng RC lại thấp hơn bảng datasheet từ 1,7 đến 7,0 dB** vì fit thuần `Ia` để trượt độ dốc cục bộ $g_m = \partial I_a / \partial V_{g1}$ và $r_p = \partial V_a / \partial I_a$. Giờ dev đã đo chạy gộp 50 điểm `ngspice` chỉ còn **0,01 giây**, phương án "lười mà chuẩn" nhất là **chạy tối ưu trực tiếp trên vector sai số ghép `[DC Ia + AC gain/phase (ngspice .ac) + THD]`** thay vì viết bộ tối ưu riêng:

| Công cụ | Stars / Issues / Cập nhật | Bản quyền & Ranh giới | Cách gắn vào GMK ("chạy thử ngay") | Bẫy / Giới hạn | 
| ----- | ----- | ----- | ----- | ----- | 
| [**lmfit/lmfit-py**](https://github.com/lmfit/lmfit-py) (v`1.3.4`) | 1.3k★ / 6 issues / Dec 2026 | **`BSD-3-Clause`** — **An toàn tích hợp** | Bọc trực tiếp `scipy.optimize` với `Parameters` có tên, ràng buộc biểu thức đại số (`expr`), ma trận tương quan và khoảng tin cậy. Dùng làm tầng tinh chỉnh cuối trên vector sai số ghép `DC Ia + AC gain` gọi batch `ngspice`. | Levenberg-Marquardt cần bề mặt mượt — nên chạy 1 bước tìm toàn cục trước nếu dễ kẹt vùng `ngspice` không hội tụ. | 
| [**optuna/optuna**](https://github.com/optuna/optuna) (v`5.1.0`) | 15.3k★ / 19 issues / Dec 2026 | **`MIT`** — **An toàn tích hợp** | Tối ưu **đa mục tiêu Pareto** (`TPE`/`NSGA-II`/`CMA-ES`) giữa 3 mục tiêu cùng lúc: sai số `Ia` vs sai số gain AC tầng RC vs THD, chạy song song đa worker SQLite. Có backend Rust thử nghiệm `Rustuna`. | Trả về tập nghiệm Pareto — cần luật chọn cứng (ví dụ: ưu tiên sai số gain AC $\le \pm 0,5$ dB trong tập có `Ia` $\le 5\%$). | 
| [**facebookresearch/nevergrad**](https://github.com/facebookresearch/nevergrad) (v`1.0.12`) | 4.3k★ / 94 issues / Dec 2026 | **`MIT`** — **An toàn tích hợp** | Tối ưu không cần đạo hàm (`NGOpt`, `CMA`, `TwoPointsDE`), chịu lỗi tốt khi `ngspice` thỉnh thoảng không hội tụ (chỉ cần trả penalty). | API đa mục tiêu được docs ghi rõ là *"work in progress / not stable"* → chỉ dùng với hàm mất mát gộp đơn mục tiêu; đa mục tiêu dùng `Optuna`. | 
| [**gdsfactory/circulax**](https://github.com/gdsfactory/circulax) (v`0.2.7`) | 67★ / 25 issues / Dec 2026 | **`Apache-2.0`** — **An toàn tích hợp** | Trình mô phỏng mạch khả vi trên JAX (DC, AC/S-param, Transient, Harmonic Balance) tính gradient chính xác bằng `jax.grad` chỉ trong 1 lượt xuôi + 1 lượt ngược. | Còn mới, cần `jax_enable_x64=True` và phải viết phương trình đèn/biến áp bằng hàm JAX (không đọc thẳng `.subckt` ngspice). Phù hợp làm nhánh thử nghiệm cho Koren/Dempwolf, không thay thế `ngspice`. | 
| [**stevengj/nlopt**](https://github.com/stevengj/nlopt) / [**ASCO**](https://asco.sourceforge.net/) / [**PySpice**](https://github.com/PySpice-org/PySpice) | `nlopt`: 2.3k★ · `PySpice`: 900★ (209 issues) | `nlopt`: **`LGPL-2.1+`** mặc định (do thư mục `luksan/`; chỉ MIT nếu build bỏ `luksan/`) · `ASCO`/`PySpice`: **`GPL`** | **Không ưu tiên:** `ASCO` cũ (2022), `PySpice` nặng bảo trì & thừa khi GMK đã chạy batch `ngspice` 0,01s trực tiếp; `nlopt` dính bẫy LGPL nếu cài wheel mặc định. | Bẫy bản quyền `luksan/` của `nlopt`. | 

* **Ghi chú Opto (`VTL5C3`/`T4B`) & Vari-Mu (`6BA6`/`6386`):** Đã xác nhận **không có** bộ fit OSS sạch bản quyền nào cho CdS opto hay đèn vari-mu; thư viện cộng đồng cũ (Norman Koren, Duncan Amps) không có giấy phép OSS tường minh → **không copy hệ số**. Thông số sơ cấp xác minh cho `VTL5C3` từ [PerkinElmer VACTROLS Handbook](http://denethor.wlu.ca/pc300/optoisolators/analogoptoisolatorintroduction.pdf): vật liệu Type 3, dải động **75 dB**, điện trở tối **10 MΩ**, điện dung ký sinh **\~3,0 pF**, attack 2,5–10 ms, release chậm hơn tới 100×, tỷ lệ lịch sử ánh sáng `RLH/RDH` = 1,10–1,50×, méo `< -80 dB` dưới 0,5 V.

## 2. Tối Ưu CPU C++ Quanh Google Highway, Thư Viện DSP Sạch Bản Quyền & Điều Kiện Để SymPy Giảm CPU

### 2.1. Thu Hẹp Khoảng Cách 6–19% Của Google Highway (Không Phải Viết Tay Intrinsics)

Dev đã đo **Google Highway (`google/highway`, 6,058★, dual `Apache-2.0 OR BSD-3-Clause`)** nhanh hơn bản cũ **2,6–2,9×** và chỉ chậm hơn SIMD viết tay **6–19%**. Đối chiếu trực tiếp [`g3doc/quick_reference.md`](https://github.com/google/highway/blob/master/g3doc/quick_reference.md) và [`hwy/contrib/math/math-inl.h`](https://github.com/google/highway/blob/master/hwy/contrib/math/math-inl.h) chỉ ra đúng 5 đòn bẩy khả năng cao đang tạo ra khoảng 6–19% đó:

1. **Độ chính xác quá chặt trong `hwy/contrib/math/math-inl.h`:** Hàm `Exp` của Highway nhắm tới **Max Error = 1 ULP** trên toàn dải `float32[-FLT_MAX, +104]` — nặng lệnh hơn nhiều so với nhu cầu vòng Newton DSP audio (\~−100 dB / 2–4 ULP). **Cách làm khôn:** Giữ nguyên khung lane SIMD & dispatch của Highway, nhưng thay riêng `Exp`/`Tanh`/`Log` trong vòng nóng bằng đa thức minimax Remez/Padé bậc thấp (tạo sẵn bằng `lolremez`/`Sollya` hoặc dùng `math_approx`). *(Chênh lệch chu kỳ cụ thể trên binary GMK: **`ĐOÁN`**, cần đo bằng `llvm-mca`/`nanobench`.)*

2. **Chi phí `HWY_DYNAMIC_DISPATCH`:** Gọi qua bảng con trỏ hàm — **chỉ dispatch 1 lần cho cả audio block** (hoặc cache `HWY_DYNAMIC_POINTER`), tuyệt đối không dispatch theo từng sample; nếu build riêng lát cắt ISA (x86 AVX2 / ARM NEON), dùng `HWY_COMPILE_ONLY_STATIC` để triệt tiêu hoàn toàn overhead.

3. **Xung đột cờ `-mavx2`/`-march`:** Truyền cờ `-m` xung đột với dynamic dispatch của Highway (issue `#1460`, `#1570`, `#1707`) → bật `HWY_SKIP_NON_BEST_BASELINE` hoặc `HWY_COMPILE_ONLY_STATIC`.

4. **Căn lề & FMA:** Dùng `Load`/`Store` trên buffer đệm căn lề thay vì `LoadU`/`StoreU` (docs Highway ghi chú vòng ít phép toán có thể chậm hơn \~1,5× khi không căn lề); dùng `MulAdd`/`NegMulAdd` (tránh biến thể `*Sub` chậm hơn trên ARM); gắn `HWY_RESTRICT` cho con trỏ; tránh tuyệt đối `ExtractLane`/`InsertLane` trong vòng nóng x86.

5. **Denormals (FTZ/DAZ):** `quick_reference.md` của Highway không bật sẵn FTZ/DAZ → phải bật ở đầu block (`_MM_SET_FLUSH_ZERO_MODE` / `juce::ScopedNoDenormals`).

### 2.2. Thư Viện SIMD, Toán Nhanh & Khối Analog C++ Dựng Sẵn (Kiểm Duyệt Bản Quyền Cho VST3)

| Thư viện | Stars / Issues / Cập nhật | Bản quyền & An toàn VST3 | Khả năng đã xác minh | Bẫy thực chiến | 
| ----- | ----- | ----- | ----- | ----- | 
| [**google/highway**](https://github.com/google/highway) | 6,058★ / 99 / Dec 2026 | **`Apache-2.0` / `BSD-3-Clause`** — **AN TOÀN** | Multi-target runtime dispatch + `math-inl.h` (1 ULP). | 5 điểm tối ưu ở Mục 2.1. | 
| [**xtensor-stack/xsimd**](https://github.com/xtensor-stack/xsimd) | 2,790★ / 64 / Dec 2026 | **`BSD-3-Clause`** — **AN TOÀN** | C++17 header-only (SSE2–AVX512, NEON, SVE). Dùng chung hệ sinh thái với `chowdsp_wdf` & `math_approx`. | Chọn ISA lúc biên dịch (`-mavx2`), không tự multi-target dispatch như Highway. | 
| [**Chowdhury-DSP/math_approx**](https://github.com/Chowdhury-DSP/math_approx) | 41★ / \~May 2026 | **`BSD-3-Clause`** — **AN TOÀN** | Header-only C++17/20, chọn bậc đa thức qua template cho `exp`, `log`, `tanh`, `sinh/cosh`, `sigmoid`, **Wright-Omega** (rất hợp mạch diode!), tương thích `xsimd` & `constexpr`. | Chủ yếu kiểm thử ở `float` (kiểm độ chính xác nếu vòng DK chạy `double`); chưa bọc sẵn cho Highway (dễ chuyển hệ số đa thức sang Highway `MulAdd`). | 
| [**unevens/hiir**](https://github.com/unevens/hiir) (HIIR v1.30) | Mirror (v1.30, 2020) | **`WTFPL`** — **AN TOÀN** *(kiểm chính sách nội bộ với WTFPL)* | Bộ lọc polyphase IIR oversampling 2× (nối tầng 4×/8×/16×) + Hilbert của Laurent de Soras, có sẵn SSE2/AVX/AVX-512/NEON (`float` & `double`). | Bậc lọc cố định lúc compile; đối tượng cần căn lề 16/32/64B; tránh lỗi stack alignment AVX trên GCC MinGW (`#54412`). | 
| [**Signalsmith-Audio/dsp**](https://github.com/Signalsmith-Audio/dsp) | 293★ / 1 / Oct 2026 | **`MIT`** — **AN TOÀN** | C++11 header-only (`fft.h`, `filters.h`, `delay.h`, `curves.h`, `rates.h`) tập trung vào đặc tính audio & aliasing. | Bộ tiện ích nhỏ, không có solver phi tuyến. | 
| [**Eigen**](https://www.google.com/search?q=https%3A%2F%2Flibeigen.gitlab.io%2F) (5.0.1 / 3.4.1) & [**romeric/Fastor**](https://github.com/romeric/Fastor) | `Fastor`: 849★ / 37 / Jul 2025 | `Eigen`: **`MPL-2.0`** · `Fastor`: **`MIT`** — **CẢ HAI AN TOÀN** | Giải ma trận Jacobian kích thước nhỏ cố định $2\times2..8\times8$ trên stack (**0 `malloc`**): `Eigen::Matrix<float,N,N>` tự unroll + SIMD; `Fastor` cực nhẹ, không RTTI, rút gọn biểu thức lúc compile (`det(inv(A)) -> 1/det(A)`). | Với `Eigen` tuyệt đối chỉ dùng kích thước cố định trong audio thread. Chưa có benchmark trực tiếp `Fastor` vs `Eigen` cho $2\times2..8\times8$ (**`ĐOÁN`**). | 
| [**Chowdhury-DSP/chowdsp_utils**](https://github.com/Chowdhury-DSP/chowdsp_utils) | 386★ / 18 / Dec 2026 | **BẪY BẢN QUYỀN HỖN HỢP:** Chỉ `buffers`/`math`/`simd` là BSD; **toàn bộ `filters`/`waveshapers`/`dsp_utils`/`compressor`/`eq` là `GPLv3`!** | `SIMDSmoothedValue`, `Polynomials` (Horner/Estrin) ở nhánh BSD. | **Cảnh báo đỏ:** Vô tình `#include` nhầm `chowdsp_filters` hay `chowdsp_waveshapers` sẽ nhiễm GPLv3 cho cả plugin VST3. | 
| [**dpiparo/vdt**](https://github.com/dpiparo/vdt) & [**jfalcou/eve**](https://github.com/jfalcou/eve) & [**shibatch/sleef**](https://github.com/shibatch/sleef) | `vdt`: 61★ · `eve`: 1,374★ · `sleef`: 872★ | `vdt`: **`LGPL-3.0`** (BẪY!) · `eve`/`sleef`: **`BSL-1.0`** | `eve` (C++20, kế nhiệm Boost.SIMD); `sleef` (AVX2/AVX-512/AArch64 `libm` vector). | **Tránh `vdt`** (LGPL inline vào binary tĩnh); `eve` ép C++20 & tự nhận là *"research project first"*; `sleef` chỉ hỗ trợ SSE2 mức thử nghiệm và không hỗ trợ Windows AArch64. | 

### 2.3. Trả Lời Thẳng Điều Kiện Của Dev: *"SymPy Chỉ Nhận Nếu Thật Sự Giảm CPU"*

* **Khi SymPy `cse()` KHÔNG giảm CPU:**

  1. Biểu thức đại số ngắn ít nhánh lặp (`-O3` của GCC/Clang đã tự GVN/CSE `+`, `-`, `*`).

  2. Vòng Newton bị nghẽn bởi một vài lời gọi `std::pow` / `std::exp` chưa được xấp xỉ — CSE chỉ cắt vài phép nhân cộng xung quanh, không đụng vào nút thắt chính.

* **Khi SymPy `cse()` + Xấp xỉ Minimax THẬT SỰ giảm CPU (đáng benchmark thử):**

  1. **Ma trận Jacobian ghép** $4\times4..8\times8$ nơi cùng một biểu thức siêu việt (`exp`, `log`, `pow` của Koren/diode) xuất hiện lặp lại ở nhiều phần tử Jacobian và vector phần dư — trình biên dịch thường bỏ sót việc gom chung hàm siêu việt không gắn thuộc tính `const` và không tự rút gọn đại số chéo (ví dụ khử `x*exp(y)/exp(y)`).

  2. **Kết hợp thay `std::pow`/`std::exp`/`std::tanh` bằng đa thức Remez/Padé giới hạn miền** trước khi sinh C++ FMA Horner/Estrin chạy trên lane Highway:

     * [**samhocevar/lolremez**](https://github.com/samhocevar/lolremez) (470★, **`WTFPL`**, build-time CLI): chạy `lolremez --float -d <deg> -r "a:b" "expr"` sinh thẳng hàm C++ Horner/FMA cho `exp`, `log`, `tanh`, `pow`, `cbrt` (lưu ý: `erf` có lỗi trên `[7,19]`).

     * [**Sollya**](https://www.google.com/search?q=https%3A%2F%2Fwww.sollya.org%2F) (`v8.0`, `CeCILL-C` build-time với ngoại lệ riêng cho code sinh ra bởi `implementpoly` từ v4.1): `fpminimax()` tối ưu hệ số trực tiếp trên lưới IEEE-754 float/double.

     * [**casadi/casadi**](https://github.com/casadi/casadi) (2,358★, tool `LGPL-3.0` nhưng **Docs mục 5.1 xác nhận mã C sinh ra thuộc `MIT-0` / không bản quyền**): hỗ trợ sâu hơn SymPy (`cse` + `const_folding` + `combine_terms` + `extract_parametric` + `separate_linear`), chỉ chạy build-time.

## 3. Thế Hệ "Test Kín" Mới, Profiling Không Nhiễu & Kiểm Thử VST3 Headless (Vượt Ngoài `pluginval` Mức 10)

### 3.1. Profiling CPU Tĩnh Không Nhiễu & Real-Time Safety (Thay Đo Tay / Chống Nhiễu Runner)

| Công cụ | Stars / Issues / Cập nhật | Bản quyền & Ranh giới | Cách dùng "lười mà chuẩn" cho GMK | Bẫy / Giới hạn OS | 
| ----- | ----- | ----- | ----- | ----- | 
| **`llvm-mca`** ([docs](https://llvm.org/docs/CommandGuide/llvm-mca.html)) | Thuộc LLVM | **`Apache-2.0 WITH LLVM-exception`** (CLI ngoài) | Bọc vòng nóng DK Newton / Highway bằng `LLVM-MCA-BEGIN` / `LLVM-MCA-END`, chạy `llvm-mca -mcpu=<target> -iterations=100` → đọc chính xác **IPC, chu kỳ thông lượng và áp lực port thực thi** với **0% nhiễu OS/CI**. Công cụ số 1 để so Highway vs SIMD viết tay và kiểm chứng SymPy/Remez có thật sự giảm chu kỳ không. | Không mô phỏng cache miss, branch prediction hay memory aliasing thực (mặc định `-noalias=true`) → luôn ghép cặp với `nanobench`. | 
| [**martinus/nanobench**](https://github.com/martinus/nanobench) | 1,763★ / 1 issue / Dec 2026 | **`MIT`** (single-header, test/dev) | Micro-benchmark C++ 1 file header duy nhất, đo trung vị, phương sai và cycles/op thực tế trên máy thật cho từng hàm kernel DK. | Nhiễu trên CI runner chia sẻ → dùng so sánh tương đối cùng runner hoặc kèm `llvm-mca`. | 
| **LLVM RealtimeSanitizer (`RTSan`)** ([docs](https://clang.llvm.org/docs/RealtimeSanitizer.html) / [rtsan](https://github.com/realtime-sanitizer/rtsan)) | Clang 20+ (repo stars: `ĐOÁN`) | **`Apache-2.0 WITH LLVM-exception`** (CI sanitizer) | Biên dịch test harness với `-fsanitize=realtime`, gắn `[[clang::nonblocking]]` vào `processBlock` / vòng giải DK → máy tự bắt `malloc`, `free`, `mutex`, syscall ở mức lệnh mà `pluginval` có thể bỏ lọt ở nhánh hiếm. | **KHÔNG hỗ trợ Windows** (README `rtsan` xác nhận rõ). Bắt buộc chạy trên **Linux CI** (hoặc `docker pull realtimesanitizer/rtsan-clang`). | 

### 3.2. Kiểm Thử VST3 Headless Tự Động & Mở Rộng "Test Kín"

| Công cụ | Stars / Issues / Cập nhật | Bản quyền & Ranh giới | Workflow "Test Kín" tự chứng minh cho GMK | Bẫy thực chiến đã chứng minh | 
| ----- | ----- | ----- | ----- | ----- | 
| [**DBraun/DawDreamer**](https://github.com/DBraun/DawDreamer) *(Ưu tiên hơn `pedalboard`)* | 1,393★ / 50 issues / Nov 2026 | **`GPL-3.0`** — **CHỈ dùng làm CI test harness ngoài** | Nạp file `.vst3` đã build bằng Python (Linux/Win/macOS, Python 3.11–3.14) để tự chạy: **(1) null-test tự động với WAV chuẩn `ngspice`**, **(2) quét sine đo THD/alias**, **(3) test tiếng rẹt zipper-noise với đường automation chính xác từng sample**. | Phải `import dawdreamer` **trước** JAX/LLVM (tránh segfault); sau `set_parameter()` cần render đoạn mồi ngắn để tham số ổn định (issue `#200`); một số VST3 đòi GUI vẫn lỗi headless. | 
| [**spotify/pedalboard**](https://github.com/spotify/pedalboard) *(Cảnh báo bẫy)* | 6,596★ / 154 / Nov 2026 | **`GPL-3.0`** — external harness | Nạp `.vst3` nhanh nhưng **dính 2 lỗi chí mạng cho CI:** **Issue `#535`** không gọi `setPlayHead`/`kPlaying` khiến một số VST3 xuất ra toàn số `0.0`; **Issue `#539`** (`reset=False`) làm hỏng trạng thái nội bộ khi kích thước block thay đổi! | Nếu buộc phải dùng `pedalboard`, luôn test ở block cố định và tránh `show_editor()` (issue `#444`/`#445` crash X11 & rò RAM trên Linux). | 
| [**Hypothesis**](https://github.com/HypothesisWorks/hypothesis) + [**Catch2**](https://github.com/catchorg/Catch2) + [**RapidCheck**](https://github.com/emil-e/rapidcheck) | `Hypothesis`: 9,446★ · `Catch2`: 21,656★ · `RapidCheck`: 1,122★ | `Hypothesis`: **`MPL-2.0`** · `Catch2`: **`BSL-1.0`** · `RapidCheck`: **`BSD-2-Clause`** | **Mở rộng "Test Kín" sang kiểm thử bất biến ngẫu nhiên + tự thu gọn ca lỗi (shrinking):** (a) Python `Hypothesis` sinh ngẫu nhiên dải tham số linh kiện → mô phỏng → thêm nhiễu → fit → kiểm sai số phục hồi (đặt `settings(deadline=None)` khi gọi SPICE); (b) C++ `Catch2`/`RapidCheck` kiểm bất biến **chia block `1` vs `64` vs `513` sample**, đối xứng stereo L/R, im lặng vào = im lặng ra, fuzz NaN/Inf/denormal. *(Bonus phát hiện từ `pedalboard#539`: [clement-basdevant/dsp-props](https://github.com/clement-basdevant/dsp-props) chuyên property-testing DSP — `ĐOÁN` license/sao, kiểm trước khi dùng.)* | `RapidCheck` cập nhật chậm hơn (Oct 2026); kiểm tương thích adapter Catch2 v3 (`ĐOÁN`). | 
| [**mph-/lcapy**](https://github.com/mph-/lcapy) | 305★ / 38 issues / Dec 2026 | **`LGPL-2.1`** — external dev tool | **"Test Kín" mạch tuyến tính hóa:** đọc netlist nhỏ tín hiệu → tính hàm truyền giải tích $H(s)$ bằng SymPy → so khớp số học với `ngspice ac`/`op` để bắt lỗi chép sơ đồ tự động. | Chỉ chạy trên mạch tuyến tính (phải tuyến tính hóa đèn/diode quanh điểm DC trước); mạch quá lớn dễ bùng nổ biểu thức SymPy. | 
| [**csteinmetz1/pyloudnorm**](https://github.com/csteinmetz1/pyloudnorm) & [**csteinmetz1/auraloss**](https://github.com/csteinmetz1/auraloss) | `pyloudnorm`: 804★ · `auraloss`: 892★ | `pyloudnorm`: **`MIT`** · `auraloss`: **`Apache-2.0`** | Tự động hóa `gmk/ear.py` & `gmk/ospick.py`: `pyloudnorm` (thuần Python/NumPy, không cần build C++) khớp âm lượng chuẩn ITU-R BS.1770-4 LUFS trước khi làm null-test; `auraloss` chấm `MR-STFT`/ESR cơ học nếu môi trường đã có PyTorch. | **Loại khỏi CI nhẹ:** `google/visqol` (không có wheel PyPI, phải build Bazel, lỗi Ubuntu 24.04 `#136`), `MTG/essentia` (`AGPL-3.0`, build C++ nặng), `GstPEAQ` (GStreamer cũ, không đạt chuẩn ITU). | 

### 3.3. Đối Chiếu Nhanh `SKiDL` vs `universal-netlist` (Hỗ Trợ Trực Tiếp Phép Thử S1 Của Dev)

* [**devbisme/skidl**](https://github.com/devbisme/skidl) (1,766★, **`MIT`**): Mạnh về viết mạch bằng Python + ERC + SPICE, nhưng với mạch analog/đèn cổ thường vướng đường dẫn thư viện ký hiệu/footprint KiCad (`lib_search_paths`, issue `#179`, discussion `#211` lỗi thiếu `GND/#PWR1`).

* [**IntelligentElectron/universal-netlist**](https://github.com/IntelligentElectron/universal-netlist) (89★, **`Apache-2.0`**): Là trình **đọc/soi thiết kế đa chuẩn EDA** (Altium, Cadence, KiCad, IPC-2581, ODB++) cho agent, **không** phải trình tạo netlist/mô phỏng SPICE → khi so với `SKiDL` trên bộ lỗi cài sẵn ở S1, lưu ý hai công cụ nằm ở hai lớp khác nhau. Nếu nguồn là `.kicad_sch`, có thể chạy thêm **`kicad-cli sch erc --format json --severity-all --exit-code-violations`** (mã thoát `5` khi có lỗi) để lấy báo cáo ERC dạng JSON không cần GUI.

* **Bonus CI kiểm ABI/Symbol ([abicheck/abicheck](https://github.com/abicheck/abicheck), `ĐOÁN` sao/license):** `abicheck compare` kiểm tự động xem nâng cấp compiler / bật Google Highway có vô tình làm hỏng ABI hay mất symbol entrypoint của thư viện/plugin hay không.

## 4. Tường Lửa Bản Quyền & Bẫy Đỏ (Bắt Buộc Kiểm Trước Khi Đưa Vào Kit/Plugin)

* **An toàn đưa vào runtime C++ VST3 thương mại:** `google/highway` (`Apache-2.0`/`BSD-3`), `xsimd` (`BSD-3`), `chowdsp_wdf` (`BSD-3`), `math_approx` (`BSD-3`), `Signalsmith-Audio/dsp` (`MIT`), `Eigen` fixed-size (`MPL-2.0`), `Fastor` (`MIT`), `HIIR` (`WTFPL`), code C sinh bởi `SymPy`/`lolremez`/`CasADi` (`MIT-0`).

* **Chỉ dùng cho Python dev-tool / bộ fit GMK:** `lmfit` (`BSD-3`), `optuna` (`MIT`), `nevergrad` (`MIT`), `OpenMagnetics/MKF` (`MIT`), `MAS` (`Apache-2.0`), `circulax` (`Apache-2.0`), `pyloudnorm` (`MIT`), `auraloss` (`Apache-2.0`), `Hypothesis` (`MPL-2.0`), `Catch2` (`BSL-1.0`), `RapidCheck` (`BSD-2`), `nanobench` (`MIT`).

* **CHỈ chạy ngoài tiến trình (CI/CLI) — CẤM link/vendor vào plugin:** `DawDreamer` (`GPL-3.0`), `pedalboard` (`GPL-3.0`), `jafit` (`GPL-3.0`), `AnalogTapeModel` JA solver (`GPL-3.0`), `chowdsp_utils` nhánh `filters`/`waveshapers`/`dsp_utils` (`GPL-3.0`), `lcapy` (`LGPL-2.1`), `vdt` (`LGPL-3.0`), `nlopt` bản mặc định có `luksan/` (`LGPL-2.1+`), `essentia` (`AGPL-3.0`).

## 5. Sổ `ĐOÁN` Còn Lại

1. Mức giảm chu kỳ CPU thực tế khi thay 1-ULP `Exp`/`Tanh` của `google/highway` bằng đa thức Remez/Padé (`math_approx`/`lolremez`) trên kernel DK thật của GMK — **`ĐOÁN`** (cần đo bằng `llvm-mca` + `nanobench`).

2. Dữ liệu `LL`/`Cw` công khai của Carnhill `VTB`, Lundahl, Sowter, Cinemag, Edcor, UTC và kho B-H mở cho thép M6 / Permalloy 80% Ni; khả năng nạp vật liệu tùy chỉnh vào `OpenMagnetics/MKF` không cần sửa engine — **`ĐOÁN`**.

3. Benchmark trực tiếp `Fastor` vs `Eigen` cho ma trận $2\times2..8\times8$; bảng độ trễ chi tiết `u10`/`u35` của `SLEEF`; việc `hwy/base.h` có helper FTZ/DAZ ẩn hay không — **`ĐOÁN`**.

4. License & số sao GitHub của `clement-basdevant/dsp-props`, `abicheck/abicheck`, `realtime-sanitizer/rtsan`, `PrincetonUniversity/magnet` (repo code) và `zhengqigao/spipe` (bị giới hạn API/policy ở lượt tra cứu này) — **`ĐOÁN`**.

## 6. Bổ Sung Các Mục Còn Thiếu Từ Vòng 1 (Đã Lọc Sạch Các Mục Dev Đã Từ Chối)

*Phần này gom toàn bộ công cụ dự phòng, công cụ ngách và bẫy kỹ thuật từ Vòng 1 chưa có mặt trong bản gửi dev trước đó (không lặp lại các mục dev đã từ chối như tự viết digitizer, bẫy `1M`, đảo chân, `pluginval` hay vượt chặn 403). Mục nào chưa mở trực tiếp file `LICENSE` gốc đều giữ nguyên nhãn **`ĐOÁN`**.*

### 6.1. Công Cụ Ngách & Dự Phòng Đáng Soi Thêm

| Nhóm | Công cụ / Repo | Stars / Cập nhật (log khảo sát) | Bản quyền | Giá trị / Vai trò cho GMK |
| ----- | ----- | ----- | ----- | ----- |
| **SPICE / Agent Workflow** | [cascode-ai/analog-canvas](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fcascode-ai%2Fanalog-canvas) | 244★ | `AGPL-3.0` (chỉ tham khảo / gọi ngoài) | Thiết kế *"SPICE fixtures + auditable agent workflow"* — trùng rất sát triết lý kiểm chứng có truy vết của GMK. |
| **WPD / Số hóa đồ thị** | [marcocaggioni/pywebplotdigitizer](https://github.com/marcocaggioni/pywebplotdigitizer) | 3★ / `2026-11-17` | **`ĐOÁN`** | Model Python Pydantic đọc/ghi trực tiếp file JSON project của **WebPlotDigitizer** (hợp với quyết định giữ WPD làm chuẩn). |
| **WPD dự phòng OSS** | [bankh/OpenDigitizer](https://github.com/bankh/OpenDigitizer) | 0★ / `2026-07-01` | `AGPL-3.0` | Fork từ WebPlotDigitizer v5.3.0 giữ mã nguồn mở (phương án dự phòng khi Automeris đóng mã nguồn v5). |
| **Từ trễ biến áp (JA)** | [Ryan-O-Connor/pyjam](https://github.com/Ryan-O-Connor/pyjam) & [RomanSzewczykC/JAmodel_Python](https://github.com/RomanSzewczykC/JAmodel_Python) | `pyjam`: 4★ (`2026-01-05`) · `JAmodel_Python`: 1★ (`2026-07-28`) | **`ĐOÁN`** | Hai bản cài đặt Jiles-Atherton bằng Python gọn nhẹ hơn `jafit` (đáng xem khi `jafit` chạy quá lâu cho `rude_tube`/`TS500`). |
| **Mạng 2-cửa biến áp / lọc** | [scikit-rf/scikit-rf](https://github.com/scikit-rf/scikit-rf) (`skrf` v`2.3.0`) | 986★ / Dec 2026 | `BSD-3-Clause` | Chuẩn hóa tính toán mạng 2-cửa, trở kháng và S-parameter khi dựng/kiểm mô hình biến áp audio và mạch lọc thụ động. |
| **Amp / Tube / Vari-Mu** | [avabag01-ai/valveforge](https://github.com/avabag01-ai/valveforge) | 0★ / `2026-12-06` | **`ĐOÁN`** | Pipeline C++/Python3 + WASM chuyển SPICE netlist → mô hình amp đèn real-time (Fender Champ 5F1) kiểm chéo với `ngspice`. |
| **Vari-Mu / Dempwolf** | [rrMacKinnon/Electrona_uTracer](https://github.com/rrMacKinnon/Electrona_uTracer) & [Muhaarnox/AVT5229-TubeTester_GUI](https://github.com/Muhaarnox/AVT5229-TubeTester_GUI) | `Electrona`: 1★ (2021) · `AVT5229`: 1★ (`2026-10-09`) | **`ĐOÁN`** | `Electrona_uTracer`: notebook ghép cặp đèn **remote-cutoff (vari-mu)**; `AVT5229`: có module fit **Dempwolf & Koren SPICE**. |
| **Dự phòng `pcbparts-mcp`** | [JPMarhefka/Partuno](https://github.com/JPMarhefka/Partuno) (v`4.0.1`) & [Farad-Labs/nexar-mcp](https://github.com/Farad-Labs/nexar-mcp) | `Partuno`: 9★ · `nexar-mcp`: 13★ | `Partuno`: `Apache-2.0` · `nexar-mcp`: **`ĐOÁN`** | Dự phòng tra linh kiện/BOM/datasheet khi bản hosted `pcbparts-mcp` chạm trần 300 lượt Mouser+DigiKey/IP/ngày (BYO API key). |
| **SPICE Bridges dự phòng** | [clanker-lover/spicebridge](https://github.com/clanker-lover/spicebridge) · [lucasgerads/spicelib-mcp](https://github.com/lucasgerads/spicelib-mcp) · [RFingAdam/mcp-ltspice-qucs](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2FRFingAdam%2Fmcp-ltspice-qucs) · [kh6570/HAbedini-qspice-mcp](https://github.com/kh6570/HAbedini-qspice-mcp) | 54★ / 8★ / 6★ / 19★ | `GPL-3.0` / `GPL-3.0-or-later` / `AGPL-3.0` / **`ĐOÁN`** | Các cầu nối MCP gọn hơn `ltspice-mcp` cho `ngspice`, `spicelib` (`.npz`), `Qucs-S`+`scikit-rf` và `QSPICE`. |
| **Netlist / KiCad / PDF** | [rohaansch/netlist-parser](https://github.com/rohaansch/netlist-parser) · [MKras/SpiceExtract](https://github.com/MKras/SpiceExtract) · [claynicholson/copper-kicad-mcp](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2Fclaynicholson%2Fcopper-kicad-mcp) · [oaslananka/kicad-mcp-pro](https://github.com/oaslananka/kicad-mcp-pro) · [hminhphi/kicad-pcb-workflow](https://github.com/hminhphi/kicad-pcb-workflow) · `pymupdf4llm` | 6★ / 1★ / 153★ / 320★ / 133★ | `copper`: `MIT` · `kicad-mcp-pro`: `AGPL-3.0` · còn lại **`ĐOÁN`** | Parser SPICE thuần Python, các nhánh KiCad phụ và `pymupdf4llm` (85,2% vs Docling 80,4% F1 trên ExtractBench cho bảng PDF số hóa sẵn). |

### 6.2. Bẫy Công Cụ & Ý Tưởng Tiện Ích Sót Từ Vòng 1

* **4 bẫy chọn tool cần tránh (đã xác minh ở Vòng 1):**
  1. **`BetterSPICE`:** Dùng `Commons Clause v1.0` (không phải OSI OSS); bản hosted `app.bspicesim.com/mcp` chỉ mở 35/48 tool (cắt vendor SPICE models, file access và kiểm chéo `ngspice`).
  2. **LTspice 26.1+ `ltspice-mcp-bridge.exe`:** Windows-only gắn GUI, tự bật cửa sổ LTspice ẩn nếu chưa mở sẵn.
  3. **`KiCAD-MCP-Server` → `Konnect-EDA`:** Nhánh Rust thế hệ mới cho KiCad 10 đã chuyển sang thương mại đóng mã nguồn sau bản 1.0 → cần ghim nhánh MIT nếu dùng.
  4. **Giới hạn `spicelib` `SpiceEditor`:** Không hỗ trợ tham số cho lệnh ghép `K`, công thức nguồn `B` chứa `=` và điện tích `Q=...`.
* **2 ý tưởng tiện ích "lười mà chuẩn" (zero-install trên sandbox):**
  1. **Audio Measurement Parser (`scipy.signal`):** Đọc trực tiếp file đo biến áp/opto (`.wav` sweep/step, REW `.frd`/`.zma`) xuất tự động FRD/phase, THD và attack/release (ms) ra CSV chuẩn.
  2. **Cache linh kiện cục bộ `~/.gmk_cache/` gắn SHA-256:** Tái sử dụng các gói datasheet/model đã qua `sources audit` + `curve-check` (`12AX7`, `ECC81`, `BC547B`, `2N5089`, `NE5532`, `1N4148`...) giữa các dự án.