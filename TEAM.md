# Nhóm Day 20

- Level học: L2
- Hình thức: nhóm
- Mã nhóm hoặc mã cá nhân Coach cấp: NHOM47

| Tài khoản GitHub hoặc bí danh | Vai vòng 1 → vòng 2 | Đóng góp |
|---|---|---|
| PHai237 (`m1`, nhóm trưởng) | Annotator overlap + Data lead → kiểm chéo QC | Gán clip_086 v0/v1, clip_004 v1; guideline v0 và công cụ quản lý task; đo IAA, tổng hợp hồ sơ; kiểm QC2 15 nhãn trên clip_158 và clip_174 |
| hung-1503 (`m2`) | Annotator overlap + Guideline owner → kiểm chéo QC | Gán clip_086 v0/v1, clip_126 v1; kiểm QC2 15 nhãn trên clip_227 và clip_406 |
| pvd2201 (`m3`) | Annotator overlap → kiểm chéo QC | Gán clip_086 v0/v1, clip_158 và clip_174 v1; kiểm QC2 15 nhãn trên clip_086 team-gold |
| hanguyen1406 (`m4`) | Annotator clip riêng → Reviewer / QA | Gán clip_227 và clip_406 v1; phân xử team-gold clip_086; kiểm QC2 15 nhãn trên clip_004 và clip_126; quyết định Release |

Bốn thành viên tự thực hiện phần gán và kiểm được phân công; nhóm trưởng tổng hợp kết quả. Nhóm dùng AI để hỗ trợ soạn tài liệu, chạy phép đo và dựng overlay. Annotator tự sửa nhãn trên CVAT; m4 quyết định nhãn phân xử và kết luận QA.

Tính độc lập: m4 không gán overlap clip và là người phân xử team-gold. Team-gold khởi tạo từ bản v1 của m1, nên điểm của m1 so với team-gold có thể thiên cao. m3 kiểm QC team-gold trên clip mình cũng gán. Không ai kiểm QC clip riêng do mình gán. QC2 kiểm trên ảnh overlay dựng từ XML v1, không mở lại trong CVAT.
