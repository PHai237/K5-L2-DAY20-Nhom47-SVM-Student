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

Trạng thái: bản phân tích đề xuất, chờ nhóm xác nhận. Phân loại: A = một người sai; B = quy tắc mơ hồ; C = khung hình quá khó nên không gán cũng hợp lệ. Frame đánh từ 0 đến 49. Nhận định hình ảnh dựa trên frame gốc và overlay, chưa mở lại trong CVAT. Có 12 ca trong edge_cases.csv; mục 1-3 dưới đây mô tả ba nhóm bất đồng chính ở v0, so sánh với v1 nằm ở cuối.

### Lịch sử khôi phục bản v0 của m1 (ngày 05/12/2026)

- Bản xuất lần 1 lúc 17:41 ngày 04/12: SHA-256 `bf2ee180035cc27f65f1c263f2e7c62fc31297c38100bc72659c4e6df6faa659`. Đây là baseline chính thức theo quyết định của Lead.
- Bản xuất lần 2 lúc 19:32 ngày 04/12 đã ghi đè lần 1: SHA-256 `e5110c3f088e9e77ebaa5149522a5bc7d137b164c82a6b88f866566c274f9371`. Giữa hai lần, m1 đã nhận danh sách ứng viên lỗi tự động trên bản lần 1 (khi đó XML của m3 đã có trên máy, XML của m2 chưa có), nên bản lần 2 không còn là gán độc lập trước phản hồi.
- Tệp lần 1 không được giữ nguyên khi bị ghi đè. Nó được dựng lại từ một bản sao cục bộ của lần xuất 1 (chuẩn hóa xuống dòng CRLF) và khớp từng byte với SHA-256 đã ghi lúc 18:53, trước khi lần xuất 2 xảy ra. Bản lần 2 được giữ làm bản sao lưu ở máy.
- Nhãn trên CVAT không bị thay đổi; các sửa đổi sau 17:41 thuộc về v1. XML v0 của m2, m3 không đổi. Toàn bộ số đo phía trên được tính lại từ ba XML này.

### 1. lane trên clip_086: style (α = 0,037) và vị trí

| Mẫu lane.style (m1, m2, m3) | Số đơn vị | Vạch |
|---|---|---|
| dashed, dashed, solid | 31 | trắng R1 |
| dashed, không khớp, solid | 19 | trắng R1, f31-49 |
| solid, solid, solid | 30 | vàng L1 |
| dashed, solid, dashed | 12 | vàng L1, đoạn xa |
| solid, không khớp, solid | 4 | vàng L1 |
| dashed, không khớp, dashed | 1 | vàng L1 |

97 đơn vị, đồng ý thô 56,8%, CI 95% [-0,091; 0,132].

- **Vạch trắng R1, f0-49 (EC-01, đề xuất A, R-LANE-02).** m1 #0 = dashed, m2 #2 = dashed, m3 #1 = solid. Frame f0, f16, f31, f45 thấy các đoạn vạch rời. Mô phỏng (không phải kết quả đo): chỉ đổi style m3 #1 thành dashed thì α = 0,815, kappa m1-m3 = 1,00.
- **Vị trí vạch trắng, f31-49 (EC-02, đề xuất A, R-LANE-02).** m2 #2 không khớp m1 #0 và m3 #1 trong 19 frame. Tại y = 673, f45: x của m1/m2/m3 = 951/843/951; f49: 997/843/976. IoU drivable của m2 giảm theo (EC-09).
- **Vạch vàng L1 đổi liền sang đứt, f29-49 (EC-03, đề xuất B, CR-01).** m1 #1 solid f0-41 và #6 dashed f29-49; m3 #0 solid f0-41 và #6 dashed f29-49; m2 chỉ #6 solid f0-49. Guideline v0 chưa quy định điểm chuyển.
- **lane.color α = 0,805 (EC-11, đề xuất A).** m1 #6 gán white f29-49, m2 #6 và m3 #6 gán yellow; ảnh thấy vạch màu vàng. Kappa m1-m2 và m1-m3 = 0,64.

### 2. road_curb: F1 0,67 (m1-m3, m2-m3) và độ lệch 10,8-12,2 px

- **Mép trái bên kia làn ngược chiều, f0-49 (EC-04, đề xuất B, CR-02).** Chỉ m3 #3 gán, tạo 50 FP với mỗi người còn lại. Mô phỏng bỏ m3 #3: F1 road_curb = 1,00 ở cả hai cặp. R-AREA-01 không giới hạn phía đường.
- **Mép phải bị xe máy che (EC-05, đề xuất C, CR-03).** Cả ba gán f0-49, không ai bật occluded. Ở f42-48, m2 #5 rút ngắn polyline (360 px ở f41, 144 px ở f45, 416 px ở f49); m1 #3 và m3 #2 vẽ xuyên qua chỗ che (506 px và 492 px ở f45).
- **Hình học của m1 (EC-12, đề xuất A, R-AREA-01).** m1 #3 dùng 2 điểm, m2 #5 4-5 điểm, m3 #2 5-7 điểm. Lệch trên 5 px: m1-m2 49/50 frame (max 14,8 px), m1-m3 48/50 (max 17,8 px), m2-m3 9/50. Tỷ lệ đạt không quá 5 px: 0,02; 0,04; 0,82.

### 3. traffic_sign và ID switch (m1-m2: 3; m2-m3: 5; m1-m3: 0)

| Cặp | Frame đổi ghép | Nguồn |
|---|---|---|
| m1-m2 | f30, f37, f42 (m2 #6 nhảy giữa m1 #1 và #6); chiều ngược lại 1 lần ở f29 (traffic_sign) | số 3 đến từ vạch vàng (EC-03) |
| m2-m3 | f29, f31, f34, f38, f39 (m2 #6 nhảy giữa m3 #0 và #6); chiều ngược lại 1 lần ở f26 (traffic_sign) | số 5 đến từ vạch vàng (EC-03) |

Script lấy số lớn hơn của hai chiều. ID switch trên 100 track-frame: 1,15; 0,00; 1,82.

- **Box của m1 lệch khỏi biển (EC-10, đề xuất A, R-SIGN-01).** F1 traffic_sign m1-m2 0,65, m1-m3 0,62, trong khi m2-m3 0,92. m1 #2 không khớp ở f16-28 và f42-47 (m1-m3, 19 frame). Ở f16-18 biển còn thấy nhưng IoU m1-m2 là 0,10; 0,00; 0,00; ở f26-28 là 0,17; 0,28; 0,45; ở f42-47 box m1 trễ về bên phải biển.
- **Biển bị che hoàn toàn, f19-25 (EC-06, đề xuất A, R-TRK-02, R-TRK-04).** m1 #2 và m3 #7 giữ box; m2 đặt outside và tạo track mới (#1 f0-18, #0 f26-49). Vắng 7 frame, lớn hơn 5, nên cách của m2 đúng quy tắc v0. XML ghi source = semi-auto cho hai track của m2; cần m2 cho biết cách tạo.

### Đề xuất thay đổi

CR-01 (EC-03), CR-02 (EC-04), CR-03 (EC-05) nằm trong cr_form.csv. Coach không cung cấp form hoặc phản hồi duyệt, nên cả ba chưa gửi, chưa được duyệt; guideline v1 giữ nội dung v0. Hướng xử lý ở v1 do Lead chốt ngày 05/12:

- EC-03: lane.style không đổi theo frame trong một track, nên đoạn liền và đoạn đứt được gán thành track riêng, như cách nhóm đã làm ở các lab trước. Đây không phải CR-01 được duyệt.
- EC-04: không thêm giới hạn mới cho road_curb; áp dụng R-AREA-01 của v0.
- EC-05: áp dụng quy tắc occluded và outside đã có ở R-TRK-02 của v0.

### So sánh v0 → v1 (cùng clip_086, 50 frame, cùng ba người; quy tắc v1 giống v0)

| Chỉ số (m1-m2 / m1-m3 / m2-m3) | v0 | v1 |
|---|---|---|
| F1 gộp | 0,86 / 0,87 / 0,84 | 0,98 / 0,99 / 0,99 |
| F1 lane | 0,76 / 1,00 / 0,76 | 1,00 / 1,00 / 1,00 |
| F1 road_curb | 1,00 / 0,67 / 0,67 | 0,94 / 0,96 / 0,95 |
| F1 traffic_sign | 0,65 / 0,62 / 0,92 | 1,00 / 1,00 / 1,00 |
| Lệch road_curb (px) | 10,8 / 12,2 / 3,8 | 2,7 / 3,8 / 2,3 |
| Kappa lane.style | 0,64 / 0,24 / -0,37 | 1,00 / 1,00 / 1,00 |
| ID switch trên 100 track-frame | 1,15 / 0,00 / 1,82 | 0,00 / 0,00 / 0,00 |

α lane.style 0,037 → 1,000; α lane.color 0,805 → 1,000 (113 đơn vị, 3 người).

- v1 được sửa theo danh sách thao tác suy ra từ so sánh ba bản v0, trong khi guideline không đổi (0/3 CR được duyệt). Mức tăng cho thấy ba bản hội tụ sau phản hồi; không dùng làm bằng chứng guideline tự nó cho kết quả độc lập như vậy.
- Còn lại chủ yếu ở road_curb: mép phải f43-49 chỉ m2 và m3 gán; cờ occluded của mép trái khác nhau ở 50/50 frame (m1, m3 bật, m2 không); hình học mép phải lệch trên 5 px ở 19, 26 và 9 frame (m1-m2, m1-m3, m2-m3). F1 không đo cờ occluded.
