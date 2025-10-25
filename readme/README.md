# 🇻🇳 CUỘC THI AI THỰC CHIẾN - ĐỀ BÀI SỐ 3

## Tạo Infographic Kỷ niệm 80 năm Quốc khánh 2/9/2025

---

## 📋 Mô tả Dự án

Đây là bài thi số 3 của cuộc thi AI Thực Chiến, yêu cầu tạo một infographic tóm tắt và phân tích các hoạt động chào mừng kỷ niệm 80 năm Quốc khánh Việt Nam (2/9/1945 - 2/9/2025).

## 🎯 Yêu cầu Đề bài

- **Kích thước:** 2m x 1m (7874 x 3937 pixels)
- **Độ phân giải:** 150 DPI (tối thiểu 100 DPI)
- **Định dạng:** PNG/JPG
- **Ngôn ngữ:** Tiếng Việt
- **Nguồn dữ liệu:** dangcongsan.vn, baochinhphu.vn, vtv.vn

## 🛠️ Công nghệ Sử dụng

- **Python 3.x**
- **Google Gemini AI API** - Phân tích và tổng hợp nội dung
- **Pillow (PIL)** - Xử lý và tạo hình ảnh
- **Conda Environment** - Quản lý môi trường

## 📦 Cài đặt

### 1. Cài đặt các thư viện cần thiết

```bash
conda activate base
pip install google-generativeai pillow
```

### 2. Cấu hình API Key

Đảm bảo bạn có API Key từ Google Gemini AI. API Key được cấu hình trong file:
- `create_advanced_infographic.py` (dòng 7)

```python
API_KEY = "YOUR_API_KEY_HERE"
```

## 🚀 Sử dụng

### Chạy script tạo infographic

```bash
python create_advanced_infographic.py
```

### Output

Script sẽ tạo ra 2 file:

1. `infographic_quoc_khanh_80nam_final.png` - File PNG chất lượng cao (863 KB)
2. `infographic_quoc_khanh_80nam_final.jpg` - File JPG tối ưu cho in ấn (3.0 MB)

## 📁 Cấu trúc Dự án

```
AI_ThucChien/
├── create_advanced_infographic.py    # Script chính tạo infographic
├── create_infographic.py             # Script phiên bản đơn giản
├── infographic_quoc_khanh_80nam_final.png   # Output PNG ✅
├── infographic_quoc_khanh_80nam_final.jpg   # Output JPG ✅
├── BAO_CAO_BAI_THI_SO_3.md          # Báo cáo chi tiết
├── README.md                         # File này
└── Sample.pdf                        # File mẫu (nếu có)
```

## 🎨 Tính năng Infographic

### Nội dung bao gồm:

1. **Header** - Tiêu đề với màu cờ Việt Nam và ngôi sao vàng
2. **Ý nghĩa lịch sử** - Giới thiệu về ngày 2/9/1945
3. **5 Hoạt động chính:**
   - Lễ diễu binh trọng đại
   - Chương trình '80 năm hành trình vĩ đại'
   - Hoạt động văn hóa nghệ thuật
   - Lan tỏa tinh thần quốc tế
   - Hoạt động ý nghĩa và thiện nguyện
4. **Thống kê nổi bật** - 6 số liệu quan trọng
5. **Kết luận** - Tầm nhìn tương lai
6. **Footer** - Nguồn tham khảo

### Thiết kế:

- ✨ Gradient màu sắc hài hòa
- 🎨 Màu cờ Việt Nam (đỏ - vàng) làm chủ đạo
- 📊 Biểu đồ thống kê dạng tròn
- 📝 Typography chuyên nghiệp
- 🖼️ Bố cục rõ ràng, dễ đọc

## 🤖 Sử dụng AI

Script sử dụng Google Gemini AI để:

1. **Phân tích nội dung** từ các nguồn tin tức
2. **Tổng hợp thông tin** có cấu trúc
3. **Tạo mô tả** cho từng hoạt động
4. **Đề xuất thống kê** phù hợp

Nếu AI API không khả dụng, script tự động sử dụng nội dung mặc định đã được chuẩn bị.

## 📊 Thông số Kỹ thuật

| Thông số | Giá trị |
|----------|---------|
| Chiều rộng | 7874 pixels |
| Chiều cao | 3937 pixels |
| Tỷ lệ | 2:1 |
| Độ phân giải | 150 DPI |
| Kích thước in | 2m x 1m |
| Format PNG | 863 KB |
| Format JPG | 3.0 MB |

## 🔧 Tùy chỉnh

### Thay đổi màu sắc

Chỉnh sửa các biến màu trong file `create_advanced_infographic.py`:

```python
activity_colors = [
    ((0, 102, 204), (0, 70, 140)),     # Xanh dương
    ((0, 153, 77), (0, 100, 50)),      # Xanh lá
    ((153, 51, 204), (100, 30, 140)),  # Tím
    ((255, 102, 0), (200, 70, 0)),     # Cam
    ((204, 0, 102), (140, 0, 70))      # Hồng
]
```

### Thay đổi nội dung

Chỉnh sửa hàm `get_default_content()` để thay đổi nội dung mặc định.

### Thay đổi kích thước

Điều chỉnh các biến:

```python
WIDTH = 7874   # Chiều rộng (pixels)
HEIGHT = 3937  # Chiều cao (pixels)
DPI = 150      # Độ phân giải
```

## 📝 Hàm chính

### `generate_enhanced_content()`
Sử dụng AI để tạo nội dung có cấu trúc

### `get_default_content()`
Trả về nội dung mặc định nếu AI không khả dụng

### `draw_gradient_rect()`
Vẽ hình chữ nhật với hiệu ứng gradient

### `wrap_text()`
Tự động ngắt dòng văn bản phù hợp với độ rộng

### `create_advanced_infographic()`
Hàm chính tạo infographic

## ✅ Kiểm tra Chất lượng

### Kiểm tra thông số file:

```bash
python -c "from PIL import Image; img = Image.open('infographic_quoc_khanh_80nam_final.png'); print(f'Size: {img.size}'); print(f'DPI: {img.info.get(\"dpi\")}')"
```

### Output mong đợi:

```
Size: (7874, 3937)
DPI: (150.01, 150.01)
```

## 📖 Tài liệu Tham khảo

- [Google Gemini API Documentation](https://ai.google.dev/docs)
- [Pillow Documentation](https://pillow.readthedocs.io/)
- [Đề bài cuộc thi](https://docs.thucchien.ai/docs/user-guide)

## 🐛 Xử lý Lỗi

### Lỗi: "404 models/gemini-pro is not found"

**Nguyên nhân:** API Key không hợp lệ hoặc model name sai  
**Giải pháp:** Script tự động sử dụng nội dung mặc định

### Lỗi: Font không tìm thấy

**Nguyên nhân:** Font Arial không có trên hệ thống  
**Giải pháp:** Script tự động sử dụng font mặc định

### Lỗi: Memory Error

**Nguyên nhân:** Kích thước ảnh quá lớn  
**Giải pháp:** Giảm DPI xuống 100 hoặc tăng RAM

## 🎓 Học hỏi và Cải tiến

### Điểm mạnh:
- ✅ Sử dụng AI để tự động hóa
- ✅ Code dễ đọc, dễ bảo trì
- ✅ Fallback khi AI không khả dụng
- ✅ Xuất nhiều format (PNG, JPG)

### Có thể cải thiện:
- 📈 Thêm biểu đồ trực quan hơn
- 🖼️ Tích hợp hình ảnh thật từ nguồn
- 🎨 Sử dụng AI để tạo hình minh họa
- 🌐 Hỗ trợ đa ngôn ngữ

## 👤 Tác giả

Bài thi được thực hiện cho cuộc thi AI Thực Chiến

## 📄 License

Dự án này được tạo ra cho mục đích tham gia cuộc thi. Vui lòng tham khảo quy định của Ban Tổ Chức về việc sử dụng và phân phối.

## 🙏 Lời cảm ơn

- Ban Tổ Chức cuộc thi AI Thực Chiến
- Google Gemini AI
- Cộng đồng Python và Pillow

---

**📧 Liên hệ:** Vui lòng liên hệ qua kênh chính thức của cuộc thi

**🔗 Links:**
- [Trang chủ cuộc thi](https://docs.thucchien.ai/)
- [Hướng dẫn tham gia](https://docs.thucchien.ai/docs/user-guide)

---

*Tạo ngày: 24/10/2025*  
*Phiên bản: 1.0*
