# Nhật ký phân xử team-gold · NHOM47

Người phân xử: Hạ — hanguyen1406 (m4), không gán overlap. Bản khởi đầu: clip_086 v1 của m1. Bản cuối có 50 frame, 9 track, 349 nhãn. ID dưới đây là ID trong XML nộp bài, frame đánh từ 0.

| Frame | Lớp / track | Quyết định của m4 | Căn cứ |
|---|---|---|---|
| 43–49 | road_curb phải #2 | Giữ outside từ f43 vì mép vỉa hè kết thúc ở f42 | R-TRK-03 |
| 6–9, 11–14, 34 | road_curb phải #2 | Bật occluded; các frame này có che khuất | R-TRK-02 |
| 0–49 | road_curb trái #8 | Giữ occluded bật vì bị che suốt clip | R-TRK-02 |
| 0–8, 11–22, 31–35 | road_curb phải #2 | Giữ hình học sau khi đối chiếu các đoạn còn bất đồng | R-AREA-01 |
| 1–2, 7–8 | road_curb trái #8 | Giữ nét đang có; đoạn che ngắn, có thể nội suy | R-AREA-01, R-TRK-02 |
| 22–28, 37–43, 47–49 | lane trắng R1 #0 | Giữ hình học vì nét nằm trên vạch | R-LANE-02 |
| Các frame được đối chiếu | drivable alternative #4 | Giữ vùng đang có | R-AREA-02 |
| 29 | traffic_sign #7 | Tắt occluded vì không bị che; giữ bật ở f28 và f36 | R-TRK-02 |
| 30–49 | Bảng xanh cạnh biển cấm | Không gán vì chưa có quy tắc cho bảng này | R-AMB-01 |

Đối chiếu với m1 v1: occluded đổi ở 9 track-frame road_curb phải và 1 track-frame traffic_sign. Không đổi lớp, thuộc tính, vòng đời hoặc tọa độ các keyframe gốc. Một keyframe được thêm tại traffic_sign f29 để đổi occluded. Khi xuất lại từ CVAT, các frame nội suy có sai khác làm tròn tọa độ tối đa khoảng 0,0142 px; polygon alternative ở f22, f27, f29, f38 được nội suy lại, IoU với bản nền 0,97–1,00.

SHA-256 XML team-gold (chuẩn hóa CRLF thành LF, cùng cách báo cáo Gold): `6ffa046f35d8a154c9746d358dec707d4b44ce0e1aa6bc5b494992914fdbc834`.

Gold khởi tạo từ m1 và giữ hình học keyframe, nên F1 m1=1,00 không phải phép đánh giá độc lập. M3 kiểm QC2 15 nhãn trên gold bằng overlay; m4 quyết định ✓ Release theo mẫu 60 nhãn toàn bộ 7 clip, không có lỗi chính được ghi nhận. Nhật ký phân xử không thay thế Phiếu QC 2.
