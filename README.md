# Xử lý ảnh bằng NumPy

Dự án tiểu luận: dùng NumPy thực hiện chuyển ảnh xám, âm bản, sepia và tách biên Sobel.

## Cài đặt
```
pip install -r requirements.txt
```

## Cách chạy
- Bỏ ảnh .jpg, .jpeg hoặc .png vào thư mục `data/`.
- `python main.py`: xử lý ảnh, kết quả lưu trong `output/`.
- `python benchmark.py`: so sánh tốc độ NumPy với vòng lặp thuần Python.

## Cấu trúc
- `image_ops.py`: các hàm xử lý ảnh
- `main.py`: chạy xử lý hàng loạt
- `benchmark.py`: đo tốc độ
- `chuong2_demo.py`: ví dụ minh họa kiến thức NumPy ở Phần 2 của báo cáo
- `kichthuoc.py`: xác định kích thước (rộng × cao, đơn vị pixel) của ảnh đầu vào