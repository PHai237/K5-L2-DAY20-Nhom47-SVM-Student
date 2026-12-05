# Exit ticket và retro · Day 20 · NHOM47

Trạng thái: cả bốn thành viên đã đồng ý (m1 chuyển lời ngày 05/12/2026). Đã có số liệu v1, team-gold, Phiếu QC 2 và gold_report.md.

## Tự chấm (7 điểm)

Câu trả lời chung. Xác nhận của từng người ở bảng cuối mục này, dưới tài khoản GitHub hoặc bí danh của mình.

1. Chỉ số đồng thuận nào thay đổi rõ nhất từ v0 sang v1? Ghi cả hai giá trị.

   Trả lời: Krippendorff α của lane.style trên clip_086 đổi từ 0,037 (CI 95% [-0,091; 0,132]) ở v0 lên 1,000 (CI [1,000; 1,000]) ở v1. F1 gộp m1-m2 / m1-m3 / m2-m3: 0,86 / 0,87 / 0,84 → 0,98 / 0,99 / 0,99; ID switch: 3 / 0 / 5 → 0 / 0 / 0. v1 được sửa sau khi đã so ba bản v0, guideline không đổi.

2. Quy tắc hoặc ca biên nào khó xử lý nhất? Ghi Rule ID hoặc CR ID và một clip/frame minh họa.

   Trả lời: R-LANE-01, R-LANE-02 (CR-01, chưa duyệt), clip_086 f29-49: vạch vàng L1 đổi từ liền sang đứt. Ở v0, m1 và m3 gán hai track, m2 gán một track solid; ID switch m1-m2 = 3 và m2-m3 = 5 đến từ vạch này (mỗi cặp còn 1 lần chiều ngược ở traffic_sign, không làm đổi số lớn hơn). Ở v1 cả ba gán hai track, ID switch 0.

3. Nhóm quyết định Release, Hold hay Rework? Dẫn cỡ mẫu và số liệu QC giải thích quyết định.

   Trả lời: ✓ Release. Mẫu 60 nhãn trên 7 clip; 0 lỗi nặng, lỗi chính 0,0% (ngưỡng 5%), 0 lỗi nhẹ, 0 ca mơ hồ chờ duyệt. F1 so với team-gold: m1 1,00 (không độc lập vì gold khởi tạo từ v1 của m1), m2 0,98, m3 0,99. Giới hạn: QC2 kiểm trên overlay dựng từ XML v1; m3 kiểm clip mình cũng gán.

| Tài khoản GitHub hoặc bí danh | Câu 1 | Câu 2 | Câu 3 |
|---|---|---|---|
| PHai237 (m1) | đồng ý | đồng ý | đồng ý |
| hung-1503 (m2) | đồng ý | đồng ý | đồng ý |
| pvd2201 (m3) | đồng ý | đồng ý | đồng ý |
| hanguyen1406 (m4) | đồng ý | đồng ý | đồng ý |

## Retro nhóm (3 điểm)

Nhóm đã đồng ý (m1 chuyển lời).

1. Bước nào trong quy trình nhóm muốn giữ lại? Vì sao?

   Gán độc lập clip_086 rồi đo IAA trước khi sửa. F1 gộp 0,84-0,87 nhưng lane.style α chỉ 0,037, nên bất đồng về style lộ ra dù F1 cao; từ đó lập được 12 ca trong edge_cases.csv.

2. Bước nào khiến nhóm mất thời gian hoặc bất đồng nhiều nhất? Nêu một tình huống cụ thể.

   Quản lý bản xuất v0: XML của m1 xuất lúc 17:41 ngày 04/12 bị bản 19:32 ghi đè, phải dựng lại và đối chiếu SHA-256 (khớp 1/1 tệp). Bất đồng nhiều nhất về nhãn: lane.style trên clip_086, 56,8% đồng ý thô trên 97 đơn vị.

3. Lần sau nhóm sẽ đổi việc gì và ai sẽ phụ trách?

   Đề xuất: xuất v0 một lần, sao lưu và ghi SHA-256 ngay (Data lead, m1); xác nhận nguồn pre-label và kênh duyệt CR trước Round 1, vì lần này có 0 nguồn pre-label và 0/3 CR được duyệt (nhóm trưởng, m1); đếm số track ngay sau mỗi lần xuất, vì một bản xuất của clip_406 (5193 byte) có 0 track và phải xuất lại, bản sau có 4 track (mỗi annotator, m1 kiểm khi nhận).
