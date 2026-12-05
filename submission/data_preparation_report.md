# Chuẩn bị dữ liệu Day 20 — NHOM47

**7/7 clip bắt buộc: ✓ Release về xử lý mặt và biển số.** 0 clip stretch được chuẩn bị. Đây là báo cáo chuẩn bị dữ liệu, không phải kết quả gán nhãn hay QC nhãn.

Đồng bộ ngày 04/12/2026 theo [privacy_refinement_report.md](privacy_refinement_report.md). Khi đồng bộ: SHA-256 của 7/7 MP4 trên máy Lead khớp báo cáo và bản sao phát hành cục bộ. Trạng thái upload Drive lấy theo báo cáo, không kiểm lại ở bước này.

## Kết quả từng clip

Mỗi clip: 50 frame, 10 s, 5 FPS, 1280×720, không âm thanh.

| Clip | Đoạn nguồn (s) | day_night | Phần tử chính | SHA-256 (16 ký tự đầu) | Quyết định |
|---|---|---|---|---|---|
| clip_086 | 2264–2274 | night | lane | `676292546e2127a2` | ✓ Release |
| clip_004 | 2817–2827 | day | road_curb | `69f6d6a2bac31ffe` | ✓ Release |
| clip_126 | 332–342 | dusk | road_curb | `aa33840f2626425e` | ✓ Release |
| clip_158 | 423–433 | night | traffic_light | `88b7ecdc8a712482` | ✓ Release |
| clip_174 | 1260–1270 | day | road_curb / traffic_sign | `7a16bc870900bdfe` | ✓ Release |
| clip_227 | 1037–1047 | night | road_curb | `477e2db8fc4d1e1b` | ✓ Release |
| clip_406 | 476–486 | day | road_curb | `78a4a7c0d49089b3` | ✓ Release |

- **clip_086**: ✓ Release. Đã sửa vùng mặt bên phải và biển số khi bị che khuất; kiểm tra 50/50 frame; đã upload và xác minh SHA-256.
- **clip_004**: ✓ Release. Đã sửa mặt người đi xe đạp và biển số xe đỗ/van; xem lại 50/50 frame đầu ra, không phát hiện lỗi riêng tư còn lại.
- **clip_126**: ✓ Release. Đã sửa mặt, biển số lệch và bỏ vùng che trên áo khi đối tượng bị khuất; kiểm tra 50/50 frame ở kích thước gốc; đã upload và xác minh SHA-256.
- **clip_158**: ✓ Release. Đã sửa biển số xe máy cuối clip và bỏ vùng che thừa trên đèn hậu; xem lại 50/50 frame đầu ra, không phát hiện lỗi riêng tư còn lại.
- **clip_174**: ✓ Release. Đã sửa biển số SUV, xe máy, van, ô tô đỏ và mặt người lái ngược chiều; xem lại 50/50 frame đầu ra, không phát hiện lỗi riêng tư còn lại.
- **clip_227**: ✓ Release. Đã sửa mặt người đi xe, em bé, mặt sát mép ảnh và biển số xe đỗ; kiểm tra 50/50 frame ở kích thước gốc; đã upload và xác minh SHA-256.
- **clip_406**: ✓ Release. Đã sửa mặt người đứng bên trái, người ngồi sau và biển số xe đỗ; kiểm tra 50/50 frame; đã upload và xác minh SHA-256.

## Mức độ kiểm tra

- Theo báo cáo bàn giao, lượt sửa cuối kiểm 200/200 frame của clip 086, 126, 227, 406 ở kích thước gốc, gồm giải mã, timestamp và checksum. Clip 004, 158, 174 giữ kết quả xem 50/50 frame của lượt trước, không kiểm lại.
- Nhận xét là kết quả quan sát khi rà, không cam kết không còn sót. Chưa đo recall phát hiện mặt và biển số. Chưa ghi nhận kiểm tra độc lập của người thứ hai.
- Pool chính thức của Coach gồm 30 clip; fingerprint danh sách `b8af8d21f04d016618a8859aebef0ca7c505973dc1bd86192dd0e533340814aa` khớp session.md, không phân công lại. Máy Lead chỉ tải 7 clip bắt buộc, chưa tải 23 clip còn lại.
- Pre-label: Coach chưa cung cấp hoặc xác nhận nguồn.

## Lịch sử

Bản đầu (làm mờ diện rộng) ở trạng thái ⏸ Hold vì vùng mờ che phần tử đường. Bản đó đã được thay bằng vùng mờ bám mặt và biển số; số liệu diện tích mờ cũ không còn đại diện cho MP4 hiện tại.

## Nguồn và ghi công

5/5 nguồn được yt-dlp truy vấn trực tiếp và trả về giấy phép `Creative Commons Attribution license (reuse allowed)`, khớp loại CC BY trong CSV. Tên phiên bản CC BY 3.0 được giữ theo CSV; chuỗi metadata của yt-dlp không ghi số phiên bản. Không tuyên bố đã xác minh mọi quyền của bên thứ ba.

YouTube yêu cầu ghi công khi tái sử dụng nguồn CC BY: [hướng dẫn giấy phép](https://support.google.com/youtube/answer/2797468?hl=en). [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) cho phép chỉnh sửa với điều kiện ghi công, dẫn giấy phép và nêu thay đổi; quyền riêng tư vẫn cần được xử lý riêng.

- **Exploring HANOI - Scenic Downtown Driving Tour - Vietnam 4K** — Vietnam Silent Routes; [video nguồn](https://www.youtube.com/watch?v=-dmbiBVPVZg); thời lượng 3778 s. Giấy phép metadata: Creative Commons Attribution (reuse allowed); CC BY 3.0 theo CSV.
- **Autumn in Hanoi - A Stunning 4K Driving Tour Through the City's Beauty** — Vietnam Silent Routes; [video nguồn](https://www.youtube.com/watch?v=Cm6lvWc9c8E); thời lượng 2318 s. Giấy phép metadata: Creative Commons Attribution (reuse allowed); CC BY 3.0 theo CSV.
- **🇻🇳 Hanoi 4K - Night Drive - Vietnam Driving Tour** — Vietnam Silent Routes; [video nguồn](https://www.youtube.com/watch?v=ESAeLT-WZdY); thời lượng 2837 s. Giấy phép metadata: Creative Commons Attribution (reuse allowed); CC BY 3.0 theo CSV.
- **🌆 Một chuyến lái xe ngắn lúc chạng vạng chiều Chủ nhật ở Sài Gòn 🚗** — Cao Duy Phong; [video nguồn](https://www.youtube.com/watch?v=jQInS_5SpD8); thời lượng 778 s. Giấy phép metadata: Creative Commons Attribution (reuse allowed); CC BY 3.0 theo CSV.
- **Trải nghiệm 🚘 Không nắng gắt, một buổi sáng lái xe thật thư thái ở Sài Gòn 🌿** — Cao Duy Phong; [video nguồn](https://www.youtube.com/watch?v=_z6S_QwVaqw); thời lượng 1354 s. Giấy phép metadata: Creative Commons Attribution (reuse allowed); CC BY 3.0 theo CSV.

Thay đổi trên cả 7 clip: lấy đoạn 10 s theo `cut_start`, lấy mẫu 5 FPS, đổi ngang 1280 px, làm mờ vùng mặt và biển số, xuất MP4 H.264, bỏ âm thanh.

## Đối chiếu bàn giao ngày 04/12/2026

- Pool canonical có 30 ID duy nhất; fingerprint khớp session. Cả 9 ID phân công (7 bắt buộc, 2 stretch) thuộc pool. CSV Coach có đúng 30 ID của pool; CSV bàn giao có đúng 7 ID bắt buộc. Các trường nguồn của 7/7 dòng khớp CSV Coach, trừ 2 trường blurring và difficulty_notes mô tả đầu ra mới.
- Tính lại SHA-256 của 7/7 MP4: khớp báo cáo, bản READY, manifest và repair_reviews.json. Hồ sơ review ghi Release và 50 frame/clip cho cả 7 clip; manifest ghi 50 frame, 5 FPS, 1280×720, 10 s, 0 audio. Đây là đối chiếu hồ sơ và checksum, không phải lượt xem video mới hay kiểm tra lại Drive.
- Đồng bộ 4 trạng thái pending_native_review còn cũ trong manifest cục bộ theo repair_reviews.json có cùng SHA-256; không đổi video hoặc kết quả quan sát. CSV Coach giữ nguyên thông tin lịch sử, không dùng ghi chú làm mờ nguồn làm bằng chứng kiểm tra đầu ra.
- Bản public đã bỏ 7 link file và 1 ID thư mục Drive nội bộ; giữ nguồn YouTube và ghi công công khai. Bản ghi có link chỉ lưu trong data/ bị Git bỏ qua.
- Không có session code gốc trong tài liệu đã đối chiếu để tái lập phép rút thăm; chỉ xác nhận fingerprint, thành viên pool và danh sách đã lưu trong session.md. Không phân công lại; 23 clip ngoài phạm vi bắt buộc chưa tải.
