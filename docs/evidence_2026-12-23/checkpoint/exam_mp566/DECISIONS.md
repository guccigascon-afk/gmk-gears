# MP566 → MP566 | Sổ

Sổ duy nhất của Project. Bảng Netlist và mục Block do `gmk.py lock` ghi; phần còn lại viết một lần, sửa khi đổi.

## Gate

Netlist hiện hành = dòng cuối bảng Netlist. `map:` = fixture cho `spice`/`dk` (`check` đếm PLACEHOLDER/PROXY/UNVERIFIED).
`lib:` = model SPICE (`init` chép `audio_std.lib` của kit; nhãn `src=` tra sổ Project rồi sổ kit). `dsp:` cần từ giai đoạn DSP:
mỗi mục là `header[+sync_map][@BOARD]` (thiếu `@BOARD` thì dùng `board:`); `<…>` = chưa điền, `check` bỏ qua.
`dsp_src:` = mọi file nguồn DSP sản phẩm (glob được; cộng `lib:`): `--release` đòi evidence mang `# dsp sha256` của đúng các file này.

- board: MAIN
- mod: none
- map: sync_map.tsv
- lib: spice/models.lib
- sources: sources/manifest.tsv
- dsp: dsp/source/mp566_dk.h@MAIN
- emit: dsp/source/mp566_dk.h --in INP,INN --out OUT
- dsp_src: dsp/source/*

## Netlist (nguồn duy nhất)

| Tên | File | sha256 (8) | Ngày | Từ |
|---|---|---|---|---|
| R1 | `netlist/MP566_R1.net` | a30e9e7e | 2026-12-23 | golden |

## Đích và cách đo (chốt một lần)

- Tham chiếu: Sound Skulptor MP566 user manual 1.1, bảng Technical specifications (sources/pdf/mp566-usermanual-01.pdf p.1-2). Không có máy thật.
- Sound brief: preamp đèn ECC81 2 tầng + 2 biến áp; MID sạch ngọt (27 dB NFB), HIGH thêm 20 dB gain và gắt hơn (7 dB NFB); IN đẩy đèn bão hòa; OUT chỉnh mức; 68 dB gain tối đa; 15 Hz-30 kHz +/-1 dB; THD < 0,04 % (1 kHz, +40 dB, +10 dBu).
- Điều kiện: nguồn mic 150 ohm, tải 10k, MID, P1=P2=1 cho gain tối đa.
- Mốc mức của donor: test guide bước 5: 1 VAC vào, LOW, LED đỏ ở ~7 VAC tại TP4; TP2 = +225 V.

## Bản đồ linh hồn (AGENTS › HW)

| Khối linh hồn | Tai nghe gì | Đại lượng + mức | Dữ liệu cần | Số đích có (nguồn) |
|---|---|---|---|---|
| V1a/V1b ECC81 + NFB R22 | hài bậc 2/3 khi đẩy IN | THD, gain MID/HIGH | đặc tuyến + dòng lưới | THD<0,04% @+10 dBu; max gain 48/68 dB (manual) |
| T1 A262A3C | LF, méo LF mức cao | FR 15 Hz, max in +20 dBu@30 Hz | Lm, lõi | manual; OEP A262A3E (proxy) |
| T2 PCW150 | LF, mức ra +26 dBu | FR | Lm, DCR, lõi | Edcor 20-20k <1 dB, THD<0,05% @1k |
| D3/D4 Z5V1 + U1/U2 | cắt cứng ở mức ra cao | max out +26 dBu | đường zener | manual |

## Gap map

| Khối của đích | Donor có gì | Khoảng cách | Móc sẵn có | Phụ thuộc gap |
|---|---|---|---|---|
| toàn mạch | MP566 là chính gear đích (không mod) | - | - | không |

Đã tìm: product page, schematic/partslist/manual/test guide rev 03 của hãng; OEP A262A3E sheet; Edcor page; Brimar/RCA 12AT7.
Thứ tự block: 1. golden netlist (không mod)

## Gap

| Gap | Nghe ra? (lệnh) | Dây chuyền (bậc: nguồn → có gì) | Đang dùng | Trạng thái |
|---|---|---|---|---|
| 12AT7 đặc tuyến + dòng lưới | chưa đo | 6: Brimar table → Ia/gm; không có Ig | 12AT7_BR UNVERIFIED | mở |
| T1 Lm, K | ac --sens | 3/4: A262A3E | PROXY | mở |
| T2 Lm, DCR, K | ac --sens | 7: hãng không công bố | PLACEHOLDER | mở |
| T1/T2 lõi (T_SAT) | chưa | không có | không mô hình | NOT AVAILABLE |

## Block

## CPU (mỗi phiên bản DSP, cùng máy)

| DSP | Netlist | CPU | Cách đo | Null với oracle |
|---|---|---|---|---|

## Trả lại từ DSP

- <ngày> · <block> · <hành vi nghe hoặc sai lệch truy về mạch>
