# Báo cáo đồng thuận (IAA) · v0 và v1

## IAA v0

- File: NHOM47_clip_086_m1.xml, NHOM47_clip_086_m2.xml, NHOM47_clip_086_m3.xml
- Frame dùng: tất cả 50
- Ghép box/polygon khi IoU ≥ 0,50; polyline khi lệch ≤ 20 px

### m1 ↔ m2

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| drivable | polygon | 100 | 0 | 0 | 1,00 | 1,00 | 1,00 | — | — |
| lane | polyline | 81 | 19 | 32 | 0,81 | 0,72 | 0,76 | 3,4 | 0,84 |
| road_curb | polyline | 50 | 0 | 0 | 1,00 | 1,00 | 1,00 | 10,8 | 0,02 |
| traffic_sign | rectangle | 30 | 13 | 20 | 0,70 | 0,60 | 0,65 | — | — |

F1 gộp (micro): **0,86**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 81 | 0,64 | tạm được (0,6–0,8) |
| lane.color | 81 | 0,64 | tạm được (0,6–0,8) |
| traffic_sign.group | 30 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **3** trên 261 track-frame đã khớp → **1,15 / 100 track-frame**

### m1 ↔ m3

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| drivable | polygon | 100 | 0 | 0 | 1,00 | 1,00 | 1,00 | — | — |
| lane | polyline | 113 | 0 | 0 | 1,00 | 1,00 | 1,00 | 2,3 | 0,92 |
| road_curb | polyline | 50 | 50 | 0 | 0,50 | 1,00 | 0,67 | 12,2 | 0,04 |
| traffic_sign | rectangle | 31 | 19 | 19 | 0,62 | 0,62 | 0,62 | — | — |

F1 gộp (micro): **0,87**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 113 | 0,24 | cần sửa quy tắc (< 0,6) |
| lane.color | 113 | 0,64 | tạm được (0,6–0,8) |
| traffic_sign.group | 31 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **0** trên 294 track-frame đã khớp → **0,00 / 100 track-frame**

### m2 ↔ m3

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| drivable | polygon | 100 | 0 | 0 | 1,00 | 1,00 | 1,00 | — | — |
| lane | polyline | 81 | 32 | 19 | 0,72 | 0,81 | 0,76 | 2,9 | 0,90 |
| road_curb | polyline | 50 | 50 | 0 | 0,50 | 1,00 | 0,67 | 3,8 | 0,82 |
| traffic_sign | rectangle | 43 | 7 | 0 | 0,86 | 1,00 | 0,92 | — | — |

F1 gộp (micro): **0,84**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 81 | -0,37 | cần sửa quy tắc (< 0,6) |
| lane.color | 81 | 1,00 | tốt (≥ 0,8) |
| traffic_sign.group | 43 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **5** trên 274 track-frame đã khớp → **1,82 / 100 track-frame**

### Krippendorff α (nominal, gộp mọi annotator)

| Thuộc tính | Số đơn vị | Số annotator | % thô | α | CI 95% (bootstrap, seed 20) | Đọc |
|---|---|---|---|---|---|---|
| traffic_light.color | 0 | 3 | — | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |
| lane.style | 97 | 3 | 56,8% | 0,037 | [-0,091; 0,132] | không dùng (< 0,667) |
| lane.color | 97 | 3 | 89,7% | 0,805 | [0,701; 0,894] | tin dùng (≥ 0,800) |
| traffic_sign.group | 43 | 3 | 100,0% | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |

α có thể thấp dù % thô cao khi một giá trị áp đảo (vd. phần lớn đèn đỏ).
CI bootstrap lấy mẫu lại theo track-frame trong clip này. Các frame liền nhau có thể phụ thuộc nhau.

### Flicker (thuộc tính đổi giữa frame liền kề mà không phải đổi thật)

| Annotator | Flicker | Track-frame | Track có flicker |
|---|---|---|---|
| m1 | 0 | 313 | — |
| m2 | 0 | 293 | — |
| m3 | 0 | 363 | — |

Đổi thật được ước lượng bằng cách bỏ đoạn ngắn hơn `--min-run` frame; nếu có file `--real-changes`, dùng file đó.

### Tệp đầu vào (SHA-256)

- `NHOM47_clip_086_m1.xml` · `be5c21ed6244501bb8e060ab69b7c53388ae0a937527e166e1cadbcdc9819335`
- `NHOM47_clip_086_m2.xml` · `de7e3d7c456070a8c967373d8ca3928f720ad09a746dc56ef11ac02547510127`
- `NHOM47_clip_086_m3.xml` · `df8dc8af66a075d4b6252cc66b1190e85bd9da9d522cfc883eeddc1609198bd7`

## IAA v1

- File: NHOM47_clip_086_m1.xml, NHOM47_clip_086_m2.xml, NHOM47_clip_086_m3.xml
- Frame dùng: tất cả 50
- Ghép box/polygon khi IoU ≥ 0,50; polyline khi lệch ≤ 20 px

### m1 ↔ m2

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| drivable | polygon | 100 | 0 | 0 | 1,00 | 1,00 | 1,00 | — | — |
| lane | polyline | 113 | 0 | 0 | 1,00 | 1,00 | 1,00 | 2,5 | 0,90 |
| road_curb | polyline | 91 | 9 | 2 | 0,91 | 0,98 | 0,94 | 2,7 | 0,80 |
| traffic_sign | rectangle | 43 | 0 | 0 | 1,00 | 1,00 | 1,00 | — | — |

F1 gộp (micro): **0,98**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 113 | 1,00 | tốt (≥ 0,8) |
| lane.color | 113 | 1,00 | tốt (≥ 0,8) |
| traffic_sign.group | 43 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **0** trên 347 track-frame đã khớp → **0,00 / 100 track-frame**

### m1 ↔ m3

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| drivable | polygon | 100 | 0 | 0 | 1,00 | 1,00 | 1,00 | — | — |
| lane | polyline | 113 | 0 | 0 | 1,00 | 1,00 | 1,00 | 2,3 | 0,92 |
| road_curb | polyline | 93 | 7 | 0 | 0,93 | 1,00 | 0,96 | 3,8 | 0,72 |
| traffic_sign | rectangle | 43 | 0 | 0 | 1,00 | 1,00 | 1,00 | — | — |

F1 gộp (micro): **0,99**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 113 | 1,00 | tốt (≥ 0,8) |
| lane.color | 113 | 1,00 | tốt (≥ 0,8) |
| traffic_sign.group | 43 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **0** trên 349 track-frame đã khớp → **0,00 / 100 track-frame**

### m2 ↔ m3

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| drivable | polygon | 100 | 0 | 0 | 1,00 | 1,00 | 1,00 | — | — |
| lane | polyline | 113 | 0 | 0 | 1,00 | 1,00 | 1,00 | 2,4 | 0,88 |
| road_curb | polyline | 95 | 5 | 5 | 0,95 | 0,95 | 0,95 | 2,3 | 0,92 |
| traffic_sign | rectangle | 43 | 0 | 0 | 1,00 | 1,00 | 1,00 | — | — |

F1 gộp (micro): **0,99**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 113 | 1,00 | tốt (≥ 0,8) |
| lane.color | 113 | 1,00 | tốt (≥ 0,8) |
| traffic_sign.group | 43 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **0** trên 351 track-frame đã khớp → **0,00 / 100 track-frame**

### Krippendorff α (nominal, gộp mọi annotator)

| Thuộc tính | Số đơn vị | Số annotator | % thô | α | CI 95% (bootstrap, seed 20) | Đọc |
|---|---|---|---|---|---|---|
| traffic_light.color | 0 | 3 | — | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |
| lane.style | 113 | 3 | 100,0% | 1,000 | [1,000; 1,000] | tin dùng (≥ 0,800) |
| lane.color | 113 | 3 | 100,0% | 1,000 | [1,000; 1,000] | tin dùng (≥ 0,800) |
| traffic_sign.group | 43 | 3 | 100,0% | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |

α có thể thấp dù % thô cao khi một giá trị áp đảo (vd. phần lớn đèn đỏ).
CI bootstrap lấy mẫu lại theo track-frame trong clip này. Các frame liền nhau có thể phụ thuộc nhau.

### Flicker (thuộc tính đổi giữa frame liền kề mà không phải đổi thật)

| Annotator | Flicker | Track-frame | Track có flicker |
|---|---|---|---|
| m1 | 0 | 349 | — |
| m2 | 0 | 356 | — |
| m3 | 0 | 356 | — |

Đổi thật được ước lượng bằng cách bỏ đoạn ngắn hơn `--min-run` frame; nếu có file `--real-changes`, dùng file đó.

### Tệp đầu vào (SHA-256)

- `NHOM47_clip_086_m1.xml` · `2e6b46e46aaf65c152664c3f66be10b2bf16e3b08468d142aca828d0b1ae7d27`
- `NHOM47_clip_086_m2.xml` · `4ac9fe0701433dd891ff03cb1869afebfa83984643f409488534cdf592f08769`
- `NHOM47_clip_086_m3.xml` · `79670c9f79e037ed04287f5885fe3613dcca466536d3408bf8ac62d42b7bbb66`

## Phân tích bất đồng

Nhóm đối chiếu XML v0/v1 và ảnh overlay trên clip_086, frame 0–49. Dưới đây là 3 bất đồng tiêu biểu trong 12 ca của edge_cases.csv. A: một người sai; B: quy tắc mơ hồ; C: khung hình quá khó. Kết quả phân xử của m4 được ghi riêng trong [team_gold_log.md](team_gold_log.md).

### 1. Vạch vàng đổi liền sang đứt — EC-03, loại B

clip_086 f29–49, R-LANE-01 và R-LANE-02: m1 và m3 gán đoạn liền, đoạn đứt thành 2 track; m2 dùng 1 track solid. Ở v0, việc ghép track trên vạch này tạo 3 ID switch ở cặp m1–m2 và 5 ở m2–m3. Ở v1, cả 3 người dùng 2 track, lane.style khớp hoàn toàn và ID switch về 0. Đây là cách áp dụng thuộc tính style cố định theo track; CR-01 vẫn chưa gửi, chưa duyệt, không phải quy tắc mới được phê duyệt.

### 2. Mép đường bên kia làn ngược chiều — EC-04, loại B

clip_086 f0–49, R-AREA-01: v0 chỉ m3 gán mép trái, tạo 50 FP khi so với mỗi bản còn lại; F1 road_curb m1–m3 và m2–m3 đều 0,67. V1 cả 3 người gán mép trái theo R-AREA-01, không thêm giới hạn phía đường khi CR-02 chưa duyệt. F1 road_curb lên 0,96 và 0,95. Cờ occluded của mép trái vẫn khác ở 50/50 frame: m1, m3 bật, m2 tắt. M4 giữ occluded bật cả clip trong team-gold vì mép bị che; F1 hình học không phản ánh khác biệt này.

### 3. Biển bị che hoàn toàn — EC-06, loại A

clip_086 f19–25, R-TRK-02 và R-TRK-04: v0 m1 và m3 vẫn giữ box, m2 đặt outside rồi tạo ID mới từ f26. Biển vắng 7 frame, vượt giới hạn dùng lại ID là 5 frame. Ở v1, cả 3 bản không có box f19–25 và tách track f0–18, f26–49. M4 giữ cách tách này; tại f29, m4 tắt occluded vì biển không bị che.

### So sánh hai vòng

| Chỉ số (m1–m2 / m1–m3 / m2–m3) | v0 | v1 |
|---|---|---|
| F1 gộp | 0,86 / 0,87 / 0,84 | 0,98 / 0,99 / 0,99 |
| Lệch road_curb (px) | 10,8 / 12,2 / 3,8 | 2,7 / 3,8 / 2,3 |
| Kappa lane.style | 0,64 / 0,24 / -0,37 | 1,00 / 1,00 / 1,00 |
| ID switch /100 track-frame | 1,15 / 0,00 / 1,82 | 0,00 / 0,00 / 0,00 |

α lane.style tăng từ 0,037 (CI 95% [-0,091; 0,132]) lên 1,000 ([1,000; 1,000]); lane.color từ 0,805 lên 1,000. V1 được sửa sau khi so 3 bản v0, trong khi 0/3 CR được duyệt và guideline giữ nguyên. Mức tăng thể hiện sự thống nhất sau phản hồi, chưa chứng minh hiệu quả độc lập của guideline. Các đơn vị bootstrap là track-frame trong cùng clip, có thể phụ thuộc theo thời gian. Không đo được kappa/α traffic_light.color vì không có cặp đèn trên overlap; traffic_sign.group chỉ có 1 giá trị nên không xác định.

Ba CR chưa gửi, chưa duyệt do chưa có kênh form hoặc phản hồi Coach được ghi nhận. Cả 3 chưa có bằng chứng xác định riêng người đề xuất, nên cột proposer để trống. CR-03 không được áp dụng như quy tắc mới; v1 dùng occluded/outside của R-TRK-02. Chưa xác định được cách tạo 2 track traffic_sign source=semi-auto của m2 v0; không tính chúng là nguồn pre-label.

### Bằng chứng baseline v0

V0 của m1 dùng lần xuất 17:41 ngày 04/12, trước phản hồi. Sau khi bị bản 19:32 ghi đè, nhóm khôi phục từ bản sao và đối chiếu khớp SHA-256 đã lưu lúc 18:53: `bf2ee180035cc27f65f1c263f2e7c62fc31297c38100bc72659c4e6df6faa659`. Bản 19:32 đã nhận phản hồi nên bị loại khỏi baseline, SHA-256 `e5110c3f088e9e77ebaa5149522a5bc7d137b164c82a6b88f866566c274f9371`. Không sửa nhãn v0 của m2, m3. Mã băm đầu vào ở các bảng trên tính sau scrub và chuẩn hóa CRLF thành LF; vì vậy khác mã băm byte của bản lưu cục bộ.
