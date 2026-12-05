# Chuẩn bị dữ liệu Day 20 — NHOM47

**7/7 clip bắt buộc: ✓ Release về xử lý mặt và biển số.** 0 clip stretch được chuẩn bị. Đây là báo cáo chuẩn bị dữ liệu, không phải kết quả gán nhãn hay QC nhãn.

Nhóm chuẩn bị 7 clip theo session.md. SHA-256 của cả 7 MP4 khớp hồ sơ kiểm tra và bản phát hành; kết quả che thông tin riêng tư được ghi trong [privacy_refinement_report.md](privacy_refinement_report.md).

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

## Mức độ kiểm tra

- Lượt sửa cuối kiểm 200/200 frame của clip 086, 126, 227, 406 ở kích thước gốc, gồm giải mã, timestamp và checksum. Clip 004, 158, 174 giữ kết quả xem 50/50 frame của lượt trước, không kiểm lại.
- Nhận xét là kết quả quan sát khi rà, không cam kết không còn sót. Chưa đo recall phát hiện mặt và biển số. Chưa ghi nhận kiểm tra độc lập của người thứ hai.
- Pool chính thức của Coach gồm 30 clip; fingerprint danh sách `b8af8d21f04d016618a8859aebef0ca7c505973dc1bd86192dd0e533340814aa` khớp session.md, không phân công lại. Nhóm chuẩn bị 7 clip bắt buộc, không chuẩn bị 23 clip còn lại của pool.
- Pre-label: Coach chưa cung cấp hoặc xác nhận nguồn.

## Nguồn và ghi công

5/5 nguồn được yt-dlp truy vấn trực tiếp và trả về giấy phép `Creative Commons Attribution license (reuse allowed)`, khớp loại CC BY trong CSV. Tên phiên bản CC BY 3.0 được giữ theo CSV; chuỗi metadata của yt-dlp không ghi số phiên bản. Không tuyên bố đã xác minh mọi quyền của bên thứ ba.

YouTube yêu cầu ghi công khi tái sử dụng nguồn CC BY: [hướng dẫn giấy phép](https://support.google.com/youtube/answer/2797468?hl=en). [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) cho phép chỉnh sửa với điều kiện ghi công, dẫn giấy phép và nêu thay đổi; quyền riêng tư vẫn cần được xử lý riêng.

- **Exploring HANOI - Scenic Downtown Driving Tour - Vietnam 4K** — Vietnam Silent Routes; [video nguồn](https://www.youtube.com/watch?v=-dmbiBVPVZg); thời lượng 3778 s. Giấy phép metadata: Creative Commons Attribution (reuse allowed); CC BY 3.0 theo CSV.
- **Autumn in Hanoi - A Stunning 4K Driving Tour Through the City's Beauty** — Vietnam Silent Routes; [video nguồn](https://www.youtube.com/watch?v=Cm6lvWc9c8E); thời lượng 2318 s. Giấy phép metadata: Creative Commons Attribution (reuse allowed); CC BY 3.0 theo CSV.
- **🇻🇳 Hanoi 4K - Night Drive - Vietnam Driving Tour** — Vietnam Silent Routes; [video nguồn](https://www.youtube.com/watch?v=ESAeLT-WZdY); thời lượng 2837 s. Giấy phép metadata: Creative Commons Attribution (reuse allowed); CC BY 3.0 theo CSV.
- **🌆 Một chuyến lái xe ngắn lúc chạng vạng chiều Chủ nhật ở Sài Gòn 🚗** — Cao Duy Phong; [video nguồn](https://www.youtube.com/watch?v=jQInS_5SpD8); thời lượng 778 s. Giấy phép metadata: Creative Commons Attribution (reuse allowed); CC BY 3.0 theo CSV.
- **Trải nghiệm 🚘 Không nắng gắt, một buổi sáng lái xe thật thư thái ở Sài Gòn 🌿** — Cao Duy Phong; [video nguồn](https://www.youtube.com/watch?v=_z6S_QwVaqw); thời lượng 1354 s. Giấy phép metadata: Creative Commons Attribution (reuse allowed); CC BY 3.0 theo CSV.

Thay đổi trên cả 7 clip: lấy đoạn 10 s theo `cut_start`, lấy mẫu 5 FPS, đổi ngang 1280 px, làm mờ vùng mặt và biển số, xuất MP4 H.264, bỏ âm thanh.
