# Kiểm tra che thông tin riêng tư · Day 20 · NHOM47

**7/7 clip ✓ Release về xử lý mặt và biển số**, tổng cộng 350 frame. Kết quả này thuộc bước chuẩn bị dữ liệu, tách biệt với QC nhãn.

Nhóm 4 thành viên; 7 clip bắt buộc, 0 stretch. Lượt sửa cuối kiểm tra trực quan 200/200 frame của 4 clip sửa; 150 frame của 3 clip đã Release giữ kết quả lượt trước, không kiểm tra lại. Xem ảnh kích thước gốc và các frame sửa; frame đánh số 0–49. Nhận xét là kết quả quan sát, không phải cam kết không thể còn sót và không phải số liệu QC nhãn.

| Clip / đường dẫn cục bộ | Frame đã xem | Kỹ thuật | Quyết định |
|---|---:|---|---|
| `data/clips/clip_086.mp4` | 50/50 | 1280×720; 5 FPS; 10 s; 0 audio | ✓ Release |
| `data/clips/clip_004.mp4` | 50/50 | 1280×720; 5 FPS; 10 s; 0 audio | ✓ Release |
| `data/clips/clip_126.mp4` | 50/50 | 1280×720; 5 FPS; 10 s; 0 audio | ✓ Release |
| `data/clips/clip_158.mp4` | 50/50 | 1280×720; 5 FPS; 10 s; 0 audio | ✓ Release |
| `data/clips/clip_174.mp4` | 50/50 | 1280×720; 5 FPS; 10 s; 0 audio | ✓ Release |
| `data/clips/clip_227.mp4` | 50/50 | 1280×720; 5 FPS; 10 s; 0 audio | ✓ Release |
| `data/clips/clip_406.mp4` | 50/50 | 1280×720; 5 FPS; 10 s; 0 audio | ✓ Release |

## Kết quả từng clip

- **clip_086**: Đã sửa vùng mặt bên phải và biển số khi bị che khuất; kiểm tra 50/50 frame.
- **clip_004**: Đã sửa mặt người đi xe đạp và biển số xe đỗ/van; xem lại 50/50 frame đầu ra, không phát hiện lỗi riêng tư còn lại.
- **clip_126**: Đã sửa mặt, biển số lệch và bỏ vùng che trên áo khi đối tượng bị khuất; kiểm tra 50/50 frame ở kích thước gốc.
- **clip_158**: Đã sửa biển số xe máy cuối clip và bỏ vùng che thừa trên đèn hậu; xem lại 50/50 frame đầu ra, không phát hiện lỗi riêng tư còn lại.
- **clip_174**: Đã sửa biển số SUV, xe máy, van, ô tô đỏ và mặt người lái ngược chiều; xem lại 50/50 frame đầu ra, không phát hiện lỗi riêng tư còn lại.
- **clip_227**: Đã sửa mặt người đi xe, em bé, mặt sát mép ảnh và biển số xe đỗ; kiểm tra 50/50 frame ở kích thước gốc.
- **clip_406**: Đã sửa mặt người đứng bên trái, người ngồi sau và biển số xe đỗ; kiểm tra 50/50 frame.

## Cách kiểm tra và hạn chế

- Cả 7 clip được xem đủ 50 frame ở 1280×720: 150 frame của clip_004, 158, 174 ở lượt trước; 200 frame của clip_086, 126, 227, 406 ở lượt sửa cuối. Kết quả chỉ phản ánh những lỗi quan sát được, chưa đo recall phát hiện mặt/biển số hoặc kiểm tra độc lập của người thứ hai.
- Chỉ che ROI mặt và biển số. Bản che diện rộng ban đầu đã được thay để giữ phần tử đường phục vụ gán nhãn. Các clip giữ 50 frame, 5 FPS, 10 s, không âm thanh; 4 clip sửa cuối đã được kiểm timestamp 0,0–9,8 s và giải mã toàn bộ bằng FFmpeg.
- Video và ảnh trước/sau chỉ lưu nội bộ. Tên nguồn, giấy phép và thay đổi được ghi trong clip_metadata.csv và data_preparation_report.md; không đưa video hoặc ảnh chưa che lên repo public.

## SHA-256 MP4 hiện tại

- clip_086: `676292546e2127a2b010355350e130e6b12af84cebff6888af53eee850d50533`
- clip_004: `69f6d6a2bac31ffee28d1ee23ff6c467014136f4c2c6fa37ff26461012e875ea`
- clip_126: `aa33840f2626425e9407e8c909df53c1fde2096bbc7171a083c2f95a126dd22c`
- clip_158: `88b7ecdc8a712482ee55384a9582f14d43dca3255b6fbff0264d3500afb1319d`
- clip_174: `7a16bc870900bdfed1612edd719234f0e27f6d9469716b5c73c08b10fa31f3b4`
- clip_227: `477e2db8fc4d1e1b9ddc5b6510478031e269670273cc22df89cf1906c26e45af`
- clip_406: `78a4a7c0d49089b371d45e81eb95dfd45d8cf5a3448902ab612649aa919e1484`
