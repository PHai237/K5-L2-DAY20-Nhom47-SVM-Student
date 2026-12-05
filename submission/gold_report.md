# So với team-gold và quyết định

Team-gold: `NHOM47_clip_086_team-gold.xml`

| Annotator | F1 (micro) | Điểm F1 /15 | ID switch | IDsw/100 track-frame |
|---|---|---|---|---|
| NHOM47_clip_086_m1 | 1,00 | 15,0 | 0 | 0,00 |
| NHOM47_clip_086_m2 | 0,98 | 15,0 | 0 | 0,00 |
| NHOM47_clip_086_m3 | 0,99 | 15,0 | 0 | 0,00 |

F1 theo lớp:

| Annotator | Lớp | TP | FP | FN | F1 |
|---|---|---|---|---|---|
| NHOM47_clip_086_m1 | drivable | 100 | 0 | 0 | 1,00 |
| NHOM47_clip_086_m1 | lane | 113 | 0 | 0 | 1,00 |
| NHOM47_clip_086_m1 | road_curb | 93 | 0 | 0 | 1,00 |
| NHOM47_clip_086_m1 | traffic_sign | 43 | 0 | 0 | 1,00 |
| NHOM47_clip_086_m2 | drivable | 100 | 0 | 0 | 1,00 |
| NHOM47_clip_086_m2 | lane | 113 | 0 | 0 | 1,00 |
| NHOM47_clip_086_m2 | road_curb | 91 | 9 | 2 | 0,94 |
| NHOM47_clip_086_m2 | traffic_sign | 43 | 0 | 0 | 1,00 |
| NHOM47_clip_086_m3 | drivable | 100 | 0 | 0 | 1,00 |
| NHOM47_clip_086_m3 | lane | 113 | 0 | 0 | 1,00 |
| NHOM47_clip_086_m3 | road_curb | 93 | 7 | 0 | 0,96 |
| NHOM47_clip_086_m3 | traffic_sign | 43 | 0 | 0 | 1,00 |

Kappa thuộc tính trên cặp khớp với gold (n = số cặp):

| Annotator | Thuộc tính | n | kappa |
|---|---|---|---|
| NHOM47_clip_086_m1 | lane.style | 113 | 1,00 |
| NHOM47_clip_086_m1 | lane.color | 113 | 1,00 |
| NHOM47_clip_086_m1 | traffic_sign.group | 43 | — |
| NHOM47_clip_086_m2 | lane.style | 113 | 1,00 |
| NHOM47_clip_086_m2 | lane.color | 113 | 1,00 |
| NHOM47_clip_086_m2 | traffic_sign.group | 43 | — |
| NHOM47_clip_086_m3 | lane.style | 113 | 1,00 |
| NHOM47_clip_086_m3 | lane.color | 113 | 1,00 |
| NHOM47_clip_086_m3 | traffic_sign.group | 43 | — |

## Phiếu QC 2

Mẫu kiểm: 60 nhãn (≥ 60) · lỗi nặng: 0 · lỗi chính: 0 (0,0%) · lỗi nhẹ: 0 · ca mơ hồ chờ duyệt: 0

**Quyết định: ✓ Release** — lý do: 0 lỗi nặng, lỗi chính 0,0% ≤ 5%, không còn ca mơ hồ chờ.

| Clip | Nhãn đã kiểm | Nhãn trong XML | Trạng thái mẫu |
|---|---:|---:|---|
| clip_086 | 15 | 349 | Đã lấy mẫu |
| clip_004 | 8 | 250 | Đã lấy mẫu |
| clip_126 | 7 | 150 | Đã lấy mẫu |
| clip_158 | 8 | 250 | Đã lấy mẫu |
| clip_174 | 7 | 236 | Đã lấy mẫu |
| clip_227 | 8 | 150 | Đã lấy mẫu |
| clip_406 | 7 | 180 | Đã lấy mẫu |

Chép số liệu vào memo 5 dòng (templates/decision.md). Rủi ro còn lại lấy từ thẻ metadata clip.

## Tệp đầu vào (SHA-256)

- `NHOM47_clip_004_m1.xml` · `d87e66feceeb119334e959b25f581a7fd925260084e678abd8e0948e63cf5318`
- `NHOM47_clip_086_m1.xml` · `2e6b46e46aaf65c152664c3f66be10b2bf16e3b08468d142aca828d0b1ae7d27`
- `NHOM47_clip_086_m2.xml` · `4ac9fe0701433dd891ff03cb1869afebfa83984643f409488534cdf592f08769`
- `NHOM47_clip_086_m3.xml` · `79670c9f79e037ed04287f5885fe3613dcca466536d3408bf8ac62d42b7bbb66`
- `NHOM47_clip_086_team-gold.xml` · `6ffa046f35d8a154c9746d358dec707d4b44ce0e1aa6bc5b494992914fdbc834`
- `NHOM47_clip_126_m2.xml` · `41b004b42b8cb846c746c40f159ed2f89c43c5e0a04d9a46af28e5321e1e1892`
- `NHOM47_clip_158_m3.xml` · `9768aec95bc044f146114779fe9b49f7da4f81be25cc8fc3053af6773c1d0f2f`
- `NHOM47_clip_174_m3.xml` · `1a15c29eb48b71c013675c79347e4f2ce935f3c9bb87da44210c92ff6d635295`
- `NHOM47_clip_227_m4.xml` · `1e7cb4a1cbd61c2906a48c531cc247b399267286dd75d8b20518d2b066c41af5`
- `NHOM47_clip_406_m4.xml` · `f0adcde8dd6b8275e5652998d536d495e4aec0d8368ed0e04089932ff1cf6e9b`
- `qc2_sheet.csv` · `8489e7392bff9179f0d759e5d4deb189fba37a6ff632e3af5b0c9f4da0682059`
