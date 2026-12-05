# Báo cáo pre-label (Task 2) · NHOM47

## Tình trạng

Không thực hiện được phép đo: Coach không cung cấp XML pre-label, model hoặc nguồn pre-label được chỉ định cho nhóm (tính đến 05/12/2026).

| Mục | Giá trị |
|---|---|
| Nguồn pre-label | Không có |
| ID track đã review | Không có |
| Tỷ lệ accept / edit / delete | Không đo được |
| Số track missed | Không đo được |
| Ví dụ missed | Không có |

## Cách xử lý

- Không chạy `svmlab.prelabel_acceptance` vì không có bản pre-label gốc.
- Không tạo XML thay thế và không ước lượng tỷ lệ. Thư mục `prelabel/` không có XML, nên lệnh kiểm hồ sơ sẽ báo thiếu hai tệp này.
- XML v0 của m2 trên clip_086 có hai track traffic_sign ghi `source=semi-auto`. Cách tạo hai track này chưa được xác nhận; chúng không được dùng làm số liệu pre-label.
