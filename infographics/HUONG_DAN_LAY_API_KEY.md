# Hướng Dẫn Lấy API Key Chính Xác

## ⚠️ Vấn Đề Hiện Tại

API key bạn đang dùng: `AIzaSyAYl_wQM8yMHUL-jZg2zuiq-XwmyA88Ye0`

**Lỗi**: Đây là format của Google API key, không phải LiteLLM Virtual Key.

Theo thông báo lỗi từ API:
```
Authentication Error, LiteLLM Virtual Key expected. 
Received=AIzaSyAYl_wQM8yMHUL-jZg2zuiq-XwmyA88Ye0, 
expected to start with 'sk-'.
```

## ✅ API Key Đúng Format

API key của cuộc thi AI Thực Chiến (LiteLLM) phải có format:

```
sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

**Đặc điểm:**
- Bắt đầu bằng `sk-`
- Sau đó là chuỗi ký tự ngẫu nhiên

## 📋 Cách Lấy API Key Đúng

### Bước 1: Truy cập trang web cuộc thi
Vào trang đăng ký/đăng nhập của AI Thực Chiến:
- https://thucchien.ai
- hoặc trang dashboard của thí sinh

### Bước 2: Tìm mục API Key
Tìm trong:
- Dashboard của thí sinh
- Mục "API Keys" hoặc "Cấu hình"
- Hoặc email xác nhận đăng ký

### Bước 3: Copy API Key
- API key sẽ có dạng: `sk-1234567890abcdef...`
- Copy toàn bộ key

### Bước 4: Cập nhật vào code

**Cách 1**: Sửa file `create_comic.py` dòng 162:
```python
API_KEY = os.getenv("THUCCHIEN_API_KEY", "sk-your-real-key-here")
```

**Cách 2**: Set biến môi trường:
```bash
export THUCCHIEN_API_KEY="sk-your-real-key-here"
```

### Bước 5: Chạy lại
```bash
python create_comic.py
```

## 🆘 Nếu Không Tìm Thấy API Key

**Liên hệ Ban Tổ Chức (BTC):**

1. **Email**: Tìm email liên hệ trên trang https://thucchien.ai
2. **Nội dung**: 
   ```
   Subject: Yêu cầu cấp API Key - Đề số 2

   Kính gửi BTC cuộc thi AI Thực Chiến,

   Em là thí sinh tham gia cuộc thi, đang thực hiện Đề số 2 (tạo truyện tranh).
   Em cần API key để sử dụng API sinh hình ảnh theo hướng dẫn tại:
   https://docs.thucchien.ai/docs/user-guide

   Thông tin thí sinh:
   - Họ tên: [Tên của bạn]
   - Email đăng ký: [Email của bạn]
   - Mã đội/thí sinh: [Nếu có]

   Em cảm ơn và mong nhận được hỗ trợ.

   Trân trọng,
   [Tên bạn]
   ```

## 📊 Kết Quả Hiện Tại

Chương trình đã chạy xong và tạo ra:

✅ **Cấu trúc truyện tranh hoàn chỉnh**:
- 9 trang (1 bìa + 8 trang nội dung)
- Layout chuyên nghiệp
- Kích thước A4 chuẩn
- File PDF: `Ky_Niem_80_Nam_Quoc_Khanh_2025.pdf`

⚠️ **Vấn đề**: Hình ảnh đều là placeholder (màu xám) vì API key không hợp lệ

## 🔄 Sau Khi Có API Key Đúng

Khi đã có API key đúng format:

1. **Cập nhật API key** (theo Bước 4 ở trên)
2. **Chạy lại chương trình**:
   ```bash
   python create_comic.py
   ```
3. **Thời gian chạy**: Khoảng 15-30 phút (tạo ~25 hình ảnh AI)
4. **Kết quả**: Truyện tranh với hình ảnh AI chất lượng cao

## 💡 Lưu Ý

- Giữ API key bí mật, không chia sẻ công khai
- API có thể có giới hạn số lượng request
- Nếu gặp lỗi rate limit, tăng `time.sleep()` trong code

## 🎯 Kế Hoạch Tiếp Theo

1. ✅ Kịch bản truyện tranh hoàn thiện
2. ✅ Code Python hoạt động tốt
3. ✅ Cấu trúc PDF đã được tạo
4. ⏳ Chờ API key hợp lệ để sinh hình ảnh thực
5. 🎨 Sau khi có hình ảnh → Nộp bài dự thi

---

**Liên hệ hỗ trợ kỹ thuật**: 
- Tài liệu API: https://docs.thucchien.ai/docs/user-guide
- Trang chủ: https://thucchien.ai

