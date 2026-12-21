# Module 1 - Project 1

Các bài tập ứng dụng web đơn giản bằng **Streamlit** trong khuôn khổ khóa học AIO.

## Cấu trúc thư mục

- `app.py`: Ứng dụng tính giai thừa (Factorial Calculator).
- `factorial.py`: Module chứa hàm đệ quy `factorial(n)`.
- `score_analysis_app.py`: Ứng dụng phân tích điểm số học sinh từ file Excel (tính trung bình và vẽ biểu đồ tròn phân phối điểm).
- `diem_hoc_sinh.xlsx`: File dữ liệu mẫu dùng cho ứng dụng phân tích điểm số.
- `requirements.txt`: Danh sách thư viện Python cần cài đặt.

## Cài đặt

1. Clone repository:
   ```bash
   git clone https://github.com/Dustin-06/AIO.git
   cd AIO/MODULE_1/Project_1
   ```
2. Tạo và kích hoạt môi trường ảo:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
3. Cài đặt thư viện:
   ```bash
   pip install -r requirements.txt
   ```

## Cách chạy ứng dụng

- Chạy ứng dụng tính giai thừa:
  ```bash
  streamlit run app.py
  ```
- Chạy ứng dụng phân tích điểm số học sinh:
  ```bash
  streamlit run score_analysis_app.py
  ```
