# Phim AI

Trang web một trang về phim trí tuệ nhân tạo (AI), viết bằng HTML và CSS thuần, không cần cài đặt.

## Nội dung
- Vì sao phim AI hấp dẫn
- Dòng thời gian phim AI từ 1968 đến nay
- 12 phim AI nên xem
- 4 chủ đề lớn: AI làm công cụ, AI có ý thức, AI vượt kiểm soát, sống chung
- AI trong làm phim
- 3 kịch bản phim ngắn tự sáng tác: *Người giữ đèn*, *Giọng của mẹ*, *Ca đêm cuối cùng*
- 3 phim hoạt hình ngắn dựng từ 3 kịch bản (thư mục `videos/`)
- 4 phim hoạt hình cho trẻ 4 đến 15 tuổi về Robot Bin: an toàn trên mạng, AI có thể sai, nghỉ màn hình, lời nói tử tế
- 3 phim hoạt hình hài về Robot Bin: Bin nấu ăn, Bin học nhảy, Bin chơi trốn tìm
- 3 phim về ý nghĩa cuộc sống: Hạt mầm, Chiếc đồng hồ của ông, Ngọn nến
- 6 phim bài học mỗi ngày: Bin nhặt rác, Giọt nước và bóng đèn, Qua đường an toàn, Đôi tay sạch, Bin du hành vũ trụ, Lời cảm ơn
- 6 phim về xe đồ chơi: xe cứu hỏa, máy xúc, xe buýt, tàu hỏa, xe cứu thương, máy bay
- 6 phim xe công trường: xe ben, xe lu, cần cẩu, xe trộn bê tông, xe ủi, cả đội cùng xây nhà
- 3 phim cần cẩu: cần trục tháp, xe cẩu thùng, cần cẩu bánh lốp
- 5 phim máy bay, tên lửa, xe tự hành: trực thăng, tên lửa lên Mặt Trăng, thủy phi cơ, xe tự lái, robot giao hàng
- Lộ trình xem gợi ý

## Cách xem
Mở file `index.html` bằng trình duyệt, hoặc xem bản trực tuyến qua GitHub Pages.

## Dựng lại video
Video được vẽ bằng Python (Pillow) và ghép bằng ffmpeg:

```
python3 tools/films.py videos 1 2 3
```

Phim cho bé:

```
cd tools && python3 kids_films.py ../videos 1 2 3 4
```

## Lồng tiếng
Giọng đọc tiếng Việt tạo bằng Piper (giọng vi_VN-vais1000-medium, chạy offline). Mỗi nhân vật được đổi cao độ riêng từ cùng một giọng nữ.
Tải giọng tại bản phát hành tts-models của sherpa-onnx trên GitHub (vits-piper-vi_VN-vais1000-medium), giải nén vào thư mục được khai báo ở `tools/ptts.py`, rồi chạy:

```
pip install piper-tts
cd tools && python3 voiced.py ../videos k1 k2 k3 k4 s1 s2 s3
```

Phim hài:

```
cd tools && python3 funny.py ../videos 1 2 3
```

Phim về ý nghĩa cuộc sống:

```
cd tools && python3 life.py ../videos 1 2 3
```

Bài học mỗi ngày:

```
cd tools && python3 topics.py ../videos 1 2 3 4 5 6
```

Phim xe đồ chơi:

```
cd tools && python3 toys.py ../videos 1 2 3 4 5 6
```

Phim xe công trường:

```
cd tools && python3 construct.py ../videos 1 2 3 4 5 6
```

Cần cẩu, máy bay, tên lửa, xe tự hành:

```
cd tools && python3 sky.py ../videos 1 2 3 4 5 6 7 8
```

## Hướng dẫn lắp ghép gạch xếp hình (6 phim)
Cách chơi an toàn, lắp ô tô, tàu hỏa, tàu thủy, máy bay và tên lửa từng bước. Mô hình tự thiết kế với gạch xếp hình loại thường, không phải hướng dẫn chính thức của hãng nào.
Dựng lại: `python3 tools/bricks.py videos intro car train ship plane rocket`

## Phim hài về các bạn động vật (6 phim)
Mèo Mướp, Chó Lu, Khỉ Tít, Voi Bông, Cánh cụt Pin, Ếch Ộp: nhân vật tự sáng tạo, có lồng tiếng.
Dựng lại: `python3 tools/animals.py videos 1 2 3 4 5 6`

## 100 phim hài ngắn
10 bạn động vật tự sáng tạo x 10 tình huống hài. Dựng lại một phim: `python3 tools/funny100.py videos SỐ_PHIM` (xem danh sách: `python3 tools/funny100.py list`).
