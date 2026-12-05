# Exit ticket và retro · Day 20 · NHOM47

## Tự chấm (7 điểm)

1. **Chỉ số thay đổi rõ nhất?** α lane.style trên clip_086 tăng từ 0,037 (CI 95% [-0,091; 0,132]) lên 1,000 ([1,000; 1,000]). F1 gộp m1–m2 / m1–m3 / m2–m3: 0,86 / 0,87 / 0,84 → 0,98 / 0,99 / 0,99; ID switch: 3 / 0 / 5 → 0 / 0 / 0. V1 được sửa sau phản hồi, guideline không đổi.
2. **Ca khó nhất?** Vạch vàng L1 đổi liền sang đứt ở clip_086 f29–49 (R-LANE-01/02, CR-01). V0 m1 và m3 gán 2 track, m2 gán 1 track solid; v1 cả 3 dùng 2 track. CR-01 vẫn chưa gửi, chưa duyệt.
3. **Vì sao Release?** M4 quyết định ✓ Release theo mẫu QC2: 60 nhãn trên 7 clip, 0 lỗi nặng, 0 lỗi chính (0,0% ≤ 5%), 0 lỗi nhẹ, 0 ca mơ hồ chờ duyệt. F1 so team-gold của m1/m2/m3 là 1,00/0,98/0,99. Gold khởi tạo từ m1; m3 kiểm gold trên clip mình cũng gán; QC2 dùng overlay, không mở lại CVAT.

Bốn thành viên đã đồng ý với 3 câu trả lời chung ngày 05/12/2026:

| Thành viên | Câu 1 | Câu 2 | Câu 3 |
|---|---|---|---|
| PHai237 (m1) | đồng ý | đồng ý | đồng ý |
| hung-1503 (m2) | đồng ý | đồng ý | đồng ý |
| pvd2201 (m3) | đồng ý | đồng ý | đồng ý |
| hanguyen1406 (m4) | đồng ý | đồng ý | đồng ý |

## Retro nhóm (3 điểm)

1. **Giữ bước nào?** Giữ việc gán độc lập rồi đo IAA. V0 có F1 0,84–0,87 nhưng α lane.style chỉ 0,037; nhờ xem từng chỉ số, nhóm ghi được 12 ca khó.
2. **Mất thời gian ở đâu?** Bản v0 của m1 bị xuất đè; nhóm phải khôi phục 1 tệp khớp SHA-256 rồi đo lại. Về nhãn, lane.style chỉ đạt 56,8% đồng ý thô trên 97 đơn vị ở v0.
3. **Lần sau đổi gì, ai phụ trách?** M1 lưu riêng v0 và checksum ngay khi nhận; mỗi annotator kiểm số track sau khi xuất. Nhóm trưởng kiểm tra sớm nguồn pre-label và kênh CR, vì lần này có 0 nguồn pre-label và 0/3 CR được duyệt.
