# 🚀 QUICK START - Tạo Comic Nhân Vật Nhất Quán

## ⚡ Setup Nhanh (2 phút)

### 1. Set API Key

```bash
export THUCCHIEN_API_KEY="sk-your-api-key-here"
```

### 2. Test ngay với 3 panels

```bash
chmod +x run_test.sh
./run_test.sh
```

Hoặc:

```bash
python generate_comic_thucchien.py test_config.yaml output_test
```

### 3. Chạy full comic (8 trang)

```bash
python generate_comic_thucchien.py comic_config.yaml output
```

---

## 📝 Config Nhanh

### Tạo config mới:

```yaml
pages:
  # Page 0: CHARACTER SHEET (BẮT BUỘC)
  - page: 0
    title: "Character Sheet"
    is_character_sheet: true
    panels:
      - panel: 1
        characters: "Nhân vật A: ...; Nhân vật B: ..."
        style: "character sheet, white background"
  
  # Page 1+: STORY
  - page: 1
    title: "Scene 1"
    panels:
      - panel: 1
        scene_focus: "Nhân vật A làm gì"
        setting: "Bối cảnh ở đâu"
        action_mood: "Hành động + tâm trạng"
        camera: "medium shot, eye-level"
        lighting: "warm morning light"
        style: "comic style, A4 vertical, no text"
```

---

## 🎯 Quy Tắc Quan Trọng

### ✅ LÀM

1. **Tạo Character Sheet đầu tiên** (page 0)
2. **Mô tả chi tiết nhân vật** trong character sheet
3. **Chỉ mô tả action/setting** ở panels sau
4. **Không lặp lại** mô tả ngoại hình

### ❌ KHÔNG LÀM

1. ❌ Bỏ qua character sheet
2. ❌ Lặp lại field `characters` ở panels sau
3. ❌ Dùng Google API key (`AIza...`)
4. ❌ Thay đổi mô tả nhân vật giữa các panels

---

## 🔍 Kiểm Tra Output

```bash
ls -lh output_test/panels/
# Phải có: p0_panel1.png (character sheet)
#         p1_panel1.png, p1_panel2.png (story panels)

ls -lh output_test/pages/
# Phải có: page_01_Test_Scene.png
```

---

## ❓ Troubleshooting

### "THUCCHIEN_API_KEY not set"

```bash
export THUCCHIEN_API_KEY="sk-xxxxx"
```

### "expected to start with 'sk-'"

Bạn đang dùng sai API key. Key của AI Thực Chiến bắt đầu bằng `sk-`, không phải `AIza...`

### Nhân vật không giống nhau?

1. Kiểm tra page 0 có `is_character_sheet: true`
2. Mô tả character chi tiết hơn
3. Xóa field `characters` khỏi panels sau page 0

### Chạy chậm?

Bình thường! Mỗi panel mất ~10-30 giây. Full 8 pages + character sheet = ~5-10 phút.

---

## 📊 So Sánh Phương Pháp

| | Gemini Image (cũ) | Nano-banana (mới) |
|---|---|---|
| Nhân vật nhất quán | ❌ Thấp | ✅ Cao |
| Cần reference image | ❌ Không hỗ trợ | ✅ Tự động |
| Lặp lại mô tả | ⚠️ Phải lặp | ✅ Không cần |
| API | Google | AI Thực Chiến |

---

## 🎓 Học Thêm

- [Hướng dẫn đồng nhất nhân vật](https://docs.thucchien.ai/docs/tips-and-tricks/consistent-character-generation)
- [README_THUCCHIEN.md](README_THUCCHIEN.md) - Hướng dẫn chi tiết

---

**Chúc bạn tạo comic thành công! 🎨**

