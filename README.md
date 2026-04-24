# Công Cụ Dịch Thuật Markdown Tự Động (Bảo Toàn Công Thức Toán Học)

Đây là một bộ công cụ (pipeline) gồm các script Python được thiết kế đặc biệt để dịch các tài liệu kỹ thuật định dạng Markdown từ Tiếng Anh sang Tiếng Việt. 

Điểm mạnh lớn nhất của bộ công cụ này là khả năng **nhận diện và bảo toàn tuyệt đối các công thức toán học LaTeX, bảng biểu HTML, và hình ảnh** - ngăn chặn việc các mô hình AI hoặc Google Dịch làm hỏng định dạng (hallucination/format corruption).

## 📂 Cấu trúc thư mục

Dự án yêu cầu cấu trúc thư mục sau (script sẽ tự động tạo nếu chưa có):
- `input md/`: Thư mục chứa các file Markdown gốc (Tiếng Anh) cần dịch.
- `temp md/`: Thư mục chứa các file trung gian sinh ra trong từng bước xử lý.
- `output md/`: Thư mục chứa các file Markdown hoàn chỉnh (Tiếng Việt) sau khi dịch xong.

## 🛠 Các thư viện yêu cầu (Prerequisites)

Để chạy bộ công cụ này trên máy tính cá nhân, bạn cần cài đặt các thư viện Python sau:

Cần phải chạy trên python 3.10 bản bất kì

```bash
pip install deep-translator tqdm transformers torch sentencepiece
```

## 🚀 Quy trình hoạt động (Pipeline)

Hệ thống hoạt động qua 9 bước tuần tự. Đặt tất cả các file cần dịch vào thư mục `input md/` trước khi bắt đầu.
### Giai đoạn 1: Chuẩn bị và làm sạch định dạng
- **Bước 0 (`colab.1.ipynb`)**: cần sử dụng tool mineru để chuyển đổi từ pdf sang md, có thể sử dụng web hoặc chạy local, đối với chạy local khuyến nghị cần có RTX3060 6gb Vram và tối thiểu 16 gb ram để không bị crash (dựa vào filecolab.1.ipynb bảo gpt chuyển sang lệnh dùng local), hoặc copy file colab.1.ipynb lên colab để chạy thủ công 
![](img/image.png)


### Giai đoạn 1: Chuẩn bị và làm sạch định dạng
- **Bước 1 (`1.py`)**: Nhận diện các khối công thức toán học nhiều dòng (`$$...$$`), xóa các dấu xuống dòng và gộp chúng thành 1 dòng duy nhất.
- **Bước 2 (`2.py`)**: Nhận diện các công thức nội tuyến (`$...$`) và đẩy chúng rớt xuống một dòng độc lập, đánh dấu bằng ký tự `/`.
- **Bước 3 (`3.py`)**: Đánh số thứ tự dòng dạng `-[số_dòng]-` vào đầu mọi dòng văn bản để giữ nguyên trật tự sau khi chia tách.
- **Bước 4 (`4.py`)**: Bóc tách các dòng chứa ký tự đặc biệt (Toán học, Bảng, Ảnh, Dòng trống) ra một file riêng (`_step4_removed.md`) để bảo tồn, không cho phép AI dịch các dòng này.
- **Bước 5 (`5.py`)**: Đếm số từ trong các dòng văn bản còn lại và chia thành 2 nhóm: câu ngắn (<10 từ) vào file `_small.md` và câu dài (>=10 từ) vào file `_big.md`.

### Giai đoạn 2: Dịch thuật
- **Bước 6 (`6.py`)**: Dịch các câu ngắn (`_small.md`) bằng **Google Translate API** (`deep-translator`). Tự động gom cụm các dòng (batching) dưới 4500 ký tự để tối ưu tốc độ và có cơ chế tự động thử lại khi rớt mạng.
- **Bước 7 (`7.py`)**: Dịch các câu dài (`_big.md`) bằng mô hình AI Deep Learning cục bộ **`VietAI/envit5-translation`**. hiện tại code k chạy đc trên GPU nên 1k trang vớicpu sẽ mất 12 tiếng

### Giai đoạn 3: Phục hồi và hoàn thiện
- **Bước 8 (`8.py`)**: Đọc cả 3 file (dòng ngắn đã dịch, dòng dài đã dịch, và dòng ký hiệu toán học đã được bảo tồn). Dựa vào thẻ mã số dòng `-[số_dòng]-`, script sẽ sắp xếp lại toàn bộ văn bản về đúng vị trí ban đầu và xóa bỏ các thẻ số này.
- **Bước 9 (`9.py`)**: Tìm các điểm nối đã bị rớt xuống dòng từ Bước 2 (có chứa dấu `/`) và hút chúng lên để gộp liền mạch lại thành đoạn văn bản hoàn chỉnh. Kết quả cuối cùng xuất ra thư mục `output md/`.

## 🏃 Hướng dẫn chạy nhanh

Nếu bạn chạy cục bộ toàn bộ trên máy:

1. Copy các file `.md` vào `input md/`.
2. Mở Terminal / Command Prompt tại thư mục dự án.
3. Chạy lần lượt các lệnh:
   ```bash
   python 1.py
   python 2.py
   python 3.py
   python 4.py
   python 5.py
   python 6.py
   python 7.py
   python 8.py
   python 9.py
   ```
4. Lấy kết quả cuối cùng ở thư mục `output md/`.

*Mẹo: Bạn có thể viết một file `run_all.bat` (Windows) hoặc `run_all.sh` (Linux/Mac) để tự động gọi cả 9 script này cùng lúc.*

## ⚠️ Xử lý sự cố (Troubleshooting)

- **Lỗi HTTP 429 Too Many Requests ở Bước 6**: Xảy ra do Google chặn IP vì gửi yêu cầu quá nhanh. Tham số `time.sleep(1)` đã được thêm vào mã để chống lại lỗi này. Nếu vẫn gặp, hãy tăng lên `time.sleep(2)`.

---
*Phát triển cho mục đích dịch thuật tài liệu kỹ thuật có độ chính xác cao.*