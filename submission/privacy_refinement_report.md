# Bàn giao video Day 20 — NHOM47

**7/7 clip ✓ Release và đã upload Drive. Lượt này chỉ sửa 4 clip 086, 126, 227, 406; giữ nguyên 3 clip đã phát hành.**

Nhóm 4 thành viên; 7 clip bắt buộc, 0 stretch. Lượt này kiểm tra trực quan 200/200 frame của 4 clip sửa; 150 frame của 3 clip đã Release giữ kết quả lượt trước, không kiểm tra lại. Xem ảnh kích thước gốc và các frame sửa; frame đánh số 0–49. Nhận xét là kết quả quan sát, không phải cam kết không thể còn sót và không phải số liệu QC nhãn.

| Clip / đường dẫn cục bộ | Frame đã xem | Kỹ thuật | Quyết định / Bàn giao |
|---|---:|---|---|
| `data/clips/clip_086.mp4` | 50/50 | 1280×720; 5 FPS; 10 s; 0 audio | ✓ Release; đã bàn giao nội bộ, SHA khớp |
| `data/clips/clip_004.mp4` | 50/50 | 1280×720; 5 FPS; 10 s; 0 audio | ✓ Release; đã bàn giao nội bộ, SHA khớp |
| `data/clips/clip_126.mp4` | 50/50 | 1280×720; 5 FPS; 10 s; 0 audio | ✓ Release; đã bàn giao nội bộ, SHA khớp |
| `data/clips/clip_158.mp4` | 50/50 | 1280×720; 5 FPS; 10 s; 0 audio | ✓ Release; đã bàn giao nội bộ, SHA khớp |
| `data/clips/clip_174.mp4` | 50/50 | 1280×720; 5 FPS; 10 s; 0 audio | ✓ Release; đã bàn giao nội bộ, SHA khớp |
| `data/clips/clip_227.mp4` | 50/50 | 1280×720; 5 FPS; 10 s; 0 audio | ✓ Release; đã bàn giao nội bộ, SHA khớp |
| `data/clips/clip_406.mp4` | 50/50 | 1280×720; 5 FPS; 10 s; 0 audio | ✓ Release; đã bàn giao nội bộ, SHA khớp |

## Kết quả từng clip

- **clip_086**: Đã sửa vùng mặt bên phải và biển số khi bị che khuất; kiểm tra 50/50 frame, ✓ Release, đã upload và xác minh SHA-256.
- **clip_004**: Đã sửa mặt người đi xe đạp và biển số xe đỗ/van; xem lại 50/50 frame đầu ra, không phát hiện lỗi riêng tư còn lại.
- **clip_126**: Đã sửa mặt, biển số lệch và bỏ vùng che trên áo khi đối tượng bị khuất; kiểm tra 50/50 frame ở kích thước gốc, ✓ Release, đã upload và xác minh SHA-256.
- **clip_158**: Đã sửa biển số xe máy cuối clip và bỏ vùng che thừa trên đèn hậu; xem lại 50/50 frame đầu ra, không phát hiện lỗi riêng tư còn lại.
- **clip_174**: Đã sửa biển số SUV, xe máy, van, ô tô đỏ và mặt người lái ngược chiều; xem lại 50/50 frame đầu ra, không phát hiện lỗi riêng tư còn lại.
- **clip_227**: Đã sửa mặt người đi xe, em bé, mặt sát mép ảnh và biển số xe đỗ; kiểm tra 50/50 frame ở kích thước gốc, ✓ Release, đã upload và xác minh SHA-256.
- **clip_406**: Đã sửa mặt người đứng bên trái, người ngồi sau và biển số xe đỗ; kiểm tra 50/50 frame, ✓ Release, đã upload và xác minh SHA-256.

## Kiểm tra và bàn giao

- Lượt này 4/4 MP4 vượt kiểm tra: 50 frame/file, 200/200 timestamp đúng 0.0, 0.2, …, 9.8 s; 1280×720, 5 FPS, 10 s, 0 audio; giải mã toàn bộ bằng FFmpeg -xerror thành công; checksum bản READY khớp bản đã xem. Không đổi thứ tự frame.
- Chỉ sửa ROI mặt/biển số từ before.mkv cục bộ đã chuẩn hóa; 0 lần tải lại nguồn, không làm lại bước chuẩn hóa nguồn. Tái sử dụng svmlab.make_clips.cut_clip; không sửa svmlab hay công cụ CVAT.
- Contact sheet trước/sau: data/preparation/refined/index.html, 70 ảnh JPEG với ô 1280×720. Ảnh trước chứa thông tin chưa che, chỉ giữ cục bộ.
- Thư mục bản đạt: data/internal_share/READY/clips/ có đủ 7 clip. ZIP READY_3of7 cũ chỉ là bản lịch sử; lượt này tạo 0 ZIP mới.
- Thư mục clips/ nội bộ (đường dẫn không công khai). Đã đọc lại 4 metadata mới sau upload; 3 clip trước giữ nguyên. Với 4 clip mới: tên, MIME video/mp4, parent ID và SHA-256 đều khớp. Không upload nguồn gốc, contact sheet hoặc REVIEW_HOLD.
- Gói REVIEW_HOLD cũ là bản lịch sử, không đại diện MP4 hiện tại và không dùng bàn giao. Xem SUPERSEDED_REVIEW_HOLD.txt.
- pool.txt và session.md giữ nguyên 2 checksum; labels.json khớp taxonomy. Không tạo task, gán nhãn, sửa guideline, commit hoặc push.

## SHA-256 MP4 hiện tại

- clip_086: `676292546e2127a2b010355350e130e6b12af84cebff6888af53eee850d50533`
- clip_004: `69f6d6a2bac31ffee28d1ee23ff6c467014136f4c2c6fa37ff26461012e875ea`
- clip_126: `aa33840f2626425e9407e8c909df53c1fde2096bbc7171a083c2f95a126dd22c`
- clip_158: `88b7ecdc8a712482ee55384a9582f14d43dca3255b6fbff0264d3500afb1319d`
- clip_174: `7a16bc870900bdfed1612edd719234f0e27f6d9469716b5c73c08b10fa31f3b4`
- clip_227: `477e2db8fc4d1e1b9ddc5b6510478031e269670273cc22df89cf1906c26e45af`
- clip_406: `78a4a7c0d49089b371d45e81eb95dfd45d8cf5a3448902ab612649aa919e1484`
