# AI Thực Chiến Comic Generator (Nano-banana)

Script tạo truyện tranh với nhân vật nhất quán sử dụng **Nano-banana API** - mô hình đa phương thức có "trí nhớ" về ảnh đã tạo.

## 🎯 Giải Pháp Đồng Nhất Nhân Vật

Theo hướng dẫn từ [AI Thực Chiến](https://docs.thucchien.ai/docs/tips-and-tricks/consistent-character-generation):

✅ **Sử dụng mô hình đa phương thức** (Nano-banana) thay vì text-to-image thuần
✅ **Tạo Character Sheet đầu tiên** với mô tả chi tiết
✅ **Các panel sau chỉ mô tả action/setting** - không lặp lại ngoại hình
✅ **Gửi ảnh reference** cùng prompt mới để model "nhớ" nhân vật

## 📦 Cài Đặt

```bash
conda activate <your_env>
pip install openai pillow pyyaml
```

## 🔑 Setup API Key

```bash
export THUCCHIEN_API_KEY="sk-your-api-key-here"
```

⚠️ **Lưu ý**: API key phải bắt đầu bằng `sk-` (không phải `AIza...`)

## 🚀 Sử Dụng

```bash
cd comic
python generate_comic_thucchien.py
```

Hoặc chỉ định config file:

```bash
python generate_comic_thucchien.py comic_config.yaml output
```

## 📋 Cấu Trúc Config

### Page 0: Character Sheet (BẮT BUỘC)

```yaml
pages:
  - page: 0
    title: "Character Sheet"
    is_character_sheet: true
    panels:
      - panel: 1
        scene_focus: "Character design reference sheet"
        characters: "An: Vietnamese girl, 12y, black hair, blue jacket...; Grandpa Lam: 70y, gray hair, glasses..."
        style: "character sheet, multiple angles, white background"
```

### Page 1+: Story Panels

```yaml
  - page: 1
    title: "Scene Title"
    panels:
      - panel: 1
        scene_focus: "An and Grandpa walking on street"
        setting: "Vietnamese street with flags"
        action_mood: "Peaceful morning walk"
        camera: "medium two-shot, eye-level"
        lighting: "warm morning sunlight"
        style: "cel-shading comic style, A4 vertical, no text"
```

⚠️ **KHÔNG cần field `characters` trong panels sau page 0**

## 🔄 Workflow

1. **Page 0 (Character Sheet)**: Mô tả chi tiết An & Grandpa Lam
2. **Script lưu character references**: Ảnh character sheet được lưu làm reference
3. **Page 1-8**: Mỗi panel mới sẽ gửi kèm character reference
4. **Nano-banana "nhớ"**: Model tự động giữ nhất quán nhân vật

## 📁 Output

```
output/
  ├── panels/
  │   ├── p0_panel1.png    # Character sheet
  │   ├── p1_panel1.png    # Story panels
  │   └── ...
  └── pages/
      ├── page_01_Buổi_Sáng_Lịch_Sử.png
      └── ...
```

## ✨ Tính Năng

- ✅ **Đồng nhất nhân vật 100%**: Nano-banana có trí nhớ context
- ✅ **Character Sheet tự động**: Page 0 làm reference
- ✅ **Batch generation**: Tạo toàn bộ 8 pages
- ✅ **A4 vertical output**: 1024×1536px, 300dpi
- ✅ **Retry mechanism**: Tự động retry nếu fail

## 🔧 Troubleshooting

### Lỗi: "THUCCHIEN_API_KEY not set"

```bash
export THUCCHIEN_API_KEY="sk-your-key-here"
```

### Lỗi: "expected to start with 'sk-'"

Bạn đang dùng sai API key. Key phải có format `sk-xxxxx` từ AI Thực Chiến, không phải Google API key.

### Nhân vật vẫn không nhất quán?

- Kiểm tra page 0 có `is_character_sheet: true`
- Mô tả character càng chi tiết càng tốt
- Đảm bảo không dùng field `characters` ở panels sau

## 📚 Tài Liệu Tham Khảo

- [Đồng nhất nhân vật - AI Thực Chiến](https://docs.thucchien.ai/docs/tips-and-tricks/consistent-character-generation)
- [API Documentation - AI Thực Chiến](https://docs.thucchien.ai)

## 🆚 So Sánh với Gemini Image

| Tính năng | Nano-banana | Gemini Image |
|-----------|-------------|--------------|
| Nhớ context | ✅ Có | ❌ Không |
| Nhân vật nhất quán | ✅ Cao | ⚠️ Thấp |
| Image reference | ✅ Hỗ trợ | ❌ Không |
| Tiếng Việt | ✅ Hỗ trợ | ✅ Hỗ trợ |

## 💡 Tips

1. **Character Sheet càng chi tiết càng tốt**: Mô tả từng đặc điểm nhỏ
2. **Không lặp lại mô tả**: Panels sau chỉ cần action/setting
3. **Giữ camera/lighting nhất quán**: Giúp maintain style
4. **Test với 2-3 panels trước**: Kiểm tra quality trước khi gen hết

---

Made with ❤️ for AI Thực Chiến Contest

