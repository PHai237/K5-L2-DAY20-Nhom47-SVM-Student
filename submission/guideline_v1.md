# Guideline v1 · Nhóm NHOM47 · Road v2.0 · 05/12/2026

Bản v1, quy tắc như v0. Chỉ gán phần tử đường, không gán xe, người. Gán ở Track mode, đủ 50 frame. Chỉ đổi quy tắc qua đề xuất (CR) đã được duyệt.

## 1. Năm lớp cốt lõi và quy tắc hình học

| Lớp, kiểu | Quy tắc | Thuộc tính bắt buộc | Lý do chọn |
|---|---|---|---|
| lane, polyline | **R-LANE-01** Vạch liền: polyline nằm giữa tâm vạch. **R-LANE-02** Vạch đứt quãng: một polyline nối tâm các đoạn vạch. **R-LANE-03** Vạch kép: hai polyline riêng, mỗi đường giữa tâm một vạch, cả hai kind=double. | position: L1/R1/L2/R2/other; style: solid/dashed; color: white/yellow/other; kind: single/double | Thành phần chính của overlap clip_086; style, color đo kappa, α |
| road_curb, polyline | **R-AREA-01** Vẽ theo ranh giới giữa mặt đường và vỉa hè. | Không có | Thành phần chính của clip_004, 126, 174, 227, 406 |
| drivable, polygon | **R-AREA-02** direct: vùng di chuyển trực tiếp; alternative: làn khác có thể chuyển sang hợp lệ. Loại trừ vỉa hè và làn ngược chiều. | area_type: direct/alternative | Xác định vùng xe được phép di chuyển |
| traffic_light, box | **R-LIGHT-02** Box bao toàn bộ cụm đèn. | color: red/yellow/green/off/unknown (theo frame); type: vehicle/pedestrian/beacon | Thành phần chính của clip_158; color đo kappa, α |
| traffic_sign, box | **R-SIGN-01** Box sát mặt biển; biển phụ gán box riêng. | group: prohibitory/mandatory/warning/information/supplementary/other | Có ở clip_174; group đo kappa, α |

## 2. Năm quy tắc quan trọng nhất cho video

1. **R-TRK-01 · ID ổn định.** Khi cùng một đối tượng xuất hiện qua nhiều frame thì giữ một track ID. Đạt: 0 lỗi đổi hoặc tách ID (QCV-21) được reviewer xác nhận.
2. **R-TRK-02 · Bị che.** Che một phần thì bật occluded; che hoàn toàn thì đặt outside. Hiện lại sau không quá 5 frame và xác định được cùng đối tượng thì dùng lại ID cũ. Đạt: 0 lỗi QCV-21, QCV-24 được xác nhận.
3. **R-TRK-03 · Kết thúc track.** Khi đối tượng ra khỏi khung, bị che hoàn toàn hoặc không còn đạt ngưỡng ở mục 3 thì đặt outside từ frame đó. Đạt: 0 lỗi QCV-24 được xác nhận.
4. **R-TRK-04 · Bắt đầu track.** Tạo track ở frame đầu tiên đối tượng đạt ngưỡng. Đối tượng hiện lại nhưng không đủ cả hai điều kiện dùng lại ID ở R-TRK-02 thì tạo track mới. Đạt: 0 lỗi QCV-24 được xác nhận.
5. **R-LIGHT-01 · Màu đèn theo thời gian.** Cập nhật color đúng frame màu thay đổi; không xác định được màu thì ghi unknown. Đạt: kappa color từ 0,8 trở lên, flicker bằng 0.

## 3. Ngưỡng và kiểm tra

- Ngưỡng nhìn thấy tối thiểu (nhóm đề xuất, áp dụng ở v0): đèn, biển cao 10 px; lane, road_curb dài 30 px.
- Mục tiêu sai lệch polyline tối đa 5 px. Script ghép polyline khi lệch trung bình không quá 20 px, box và polygon khi IoU từ 0,5.
- Không áp giới hạn cứng 10 px dịch chuyển giữa hai frame vì camera di chuyển. Ứng viên QCV-23 phải mở CVAT xác nhận trước khi ghi lỗi.
- CVAT điền sẵn giá trị mặc định cho thuộc tính: phải kiểm và chọn đúng ở từng track.

## 4. Ca chưa rõ

**R-AMB-01** Khi gặp ca chưa có quy tắc thì ghi clip, frame vào edge_cases.csv và gửi CR; không tự đặt quy tắc. Còn để ngỏ: mép đường không có vỉa hè; position của hai đường trong vạch kép; cụm đèn hiện nhiều màu cùng lúc; biển quay ngược hoặc nghiêng nhiều.

Ví dụ và gán thử 3 frame: Round 1 đã xong, không có kết quả gán thử được ghi nhận; không bổ sung hồi tố. Pre-label: Coach chưa cung cấp hoặc xác nhận nguồn. Nguồn quy tắc: Road v2.0, repo lab, nhóm thống nhất. Dùng nguyên Rule ID ở edge case, CR, changelog, QC.
