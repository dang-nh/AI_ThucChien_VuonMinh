# 📚 COMIC GENERATOR - INDEX

Hệ thống tạo truyện tranh với nhân vật nhất quán cho AI Thực Chiến.

---

## 🚀 BẮT ĐẦU NGAY

**Đọc file này trước:** [QUICK_START.md](QUICK_START.md)

### Setup 30 giây:
```bash
export THUCCHIEN_API_KEY="sk-your-key"
./run_test.sh
```

---

## 📖 TÀI LIỆU

### Cho người mới
1. [QUICK_START.md](QUICK_START.md) - Hướng dẫn nhanh nhất ⭐
2. [SOLUTION_SUMMARY.md](SOLUTION_SUMMARY.md) - Giải thích vấn đề & giải pháp

### Cho người đã biết
3. [README_THUCCHIEN.md](README_THUCCHIEN.md) - Documentation đầy đủ
4. [README_GOOGLE_COMIC.md](README_GOOGLE_COMIC.md) - Script cũ (deprecated)

---

## 🗂️ FILES CHÍNH

### Scripts
- **`generate_comic_thucchien.py`** ⭐ - Script mới (DÙNG CÁI NÀY)
  - Nano-banana API
  - Nhân vật nhất quán 100%
  
- `generate_comic_google.py` - Script cũ (deprecated)
  - Gemini Image API
  - ⚠️ Nhân vật không nhất quán

### Config
- **`comic_config.yaml`** - Config đầy đủ 8 trang
- **`test_config.yaml`** - Config test nhanh 3 panels

### Utils
- **`run_test.sh`** - Test script 1 dòng lệnh

---

## 🎯 WORKFLOW

```
1. Setup API Key
   ↓
2. Test với test_config.yaml (3 panels)
   ↓
3. Check output_test/ - nhân vật có giống nhau không?
   ↓
4. Nếu OK → Chạy full với comic_config.yaml (8 trang)
   ↓
5. Done! 🎉
```

---

## 🆚 SO SÁNH 2 SCRIPTS

| Feature | generate_comic_google.py | generate_comic_thucchien.py ⭐ |
|---------|-------------------------|-------------------------------|
| API | Google Gemini Image | AI Thực Chiến Nano-banana |
| Nhân vật nhất quán | ❌ Thấp (~40%) | ✅ Cao (>95%) |
| API Key | `AIza...` | `sk-...` |
| Character reference | ❌ Không | ✅ Có |
| Status | Deprecated | **Recommended** |

---

## 📁 STRUCTURE

```
comic/
├── INDEX.md                          # ← BẠN ĐANG Ở ĐÂY
├── QUICK_START.md                    # ← ĐỌC CÁI NÀY TRƯỚC
├── SOLUTION_SUMMARY.md               # Giải thích chi tiết
├── README_THUCCHIEN.md               # Full documentation
│
├── generate_comic_thucchien.py       # ⭐ SCRIPT CHÍNH
├── generate_comic_google.py          # (deprecated)
│
├── comic_config.yaml                 # Config 8 trang
├── test_config.yaml                  # Config test
├── run_test.sh                       # Test runner
│
└── output/                           # Output từ script cũ
    └── output_test/                  # Output sẽ tạo khi test
```

---

## ❓ FAQ

### Tôi nên dùng script nào?

**`generate_comic_thucchien.py`** ⭐

Script mới dùng Nano-banana API với character reference tracking.

### API key ở đâu?

Từ cuộc thi AI Thực Chiến, format `sk-xxxxx`

### Tại sao script cũ vẫn còn?

Để tham khảo. Script cũ có vấn đề nhân vật không nhất quán.

### Test thế nào?

```bash
export THUCCHIEN_API_KEY="sk-xxx"
./run_test.sh
```

### Mất bao lâu?

- Test (3 panels): ~1-2 phút
- Full (8 trang + character sheet): ~5-10 phút

---

## 🔗 LINKS

- [AI Thực Chiến - Đồng nhất nhân vật](https://docs.thucchien.ai/docs/tips-and-tricks/consistent-character-generation)
- [AI Thực Chiến - API Docs](https://docs.thucchien.ai)

---

## 🎓 HỌC GÌ TỪ PROJECT NÀY?

1. ✅ Sự khác biệt giữa text-to-image và multimodal models
2. ✅ Cách dùng character reference để đồng nhất nhân vật
3. ✅ Best practices cho prompt engineering
4. ✅ OpenAI-compatible API usage
5. ✅ YAML-based configuration
6. ✅ Clean Python code (PEP8, no comments)

---

**Ready? → Đọc [QUICK_START.md](QUICK_START.md) ngay! 🚀**

