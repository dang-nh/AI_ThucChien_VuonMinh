# 📚 CHỈ MỤC TỔNG - AI THỰC CHIẾN

> **Mục đích**: Tìm nhanh mọi thứ bạn cần cho cuộc thi

---

## 🚀 BẮT ĐẦU NHANH

### Mới bắt đầu? Đọc theo thứ tự:
1. **`QUICK_START_GUIDE.md`** ← BẮT ĐẦU ĐÂY (5 phút setup)
2. **`SUMMARY_FINAL.md`** ← Xem tổng quan đã có gì
3. **`CONG_CU_THI_DAU_DAY_DU.md`** ← Copy scripts/prompts từ đây

### Đã setup xong? Đang thi?
→ **Xem mục [THEO LOẠI ĐỀ BÀI](#theo-loại-đề-bài)** bên dưới

---

## 📖 TÀI LIỆU HƯỚNG DẪN

### Chính (BẮT BUỘC ĐỌC)
| File | Mục đích | Thời gian đọc |
|------|----------|---------------|
| `QUICK_START_GUIDE.md` | Setup nhanh, chạy demo | 5 phút |
| `CONG_CU_THI_DAU_DAY_DU.md` | Hướng dẫn chi tiết, copy everything | 20 phút (chỉ cần đọc phần liên quan) |
| `SUMMARY_FINAL.md` | Tổng kết những gì đã có | 3 phút |

### Phụ (Tham khảo khi cần)
| File | Nội dung |
|------|----------|
| `comic/README_THUCCHIEN.md` | Cách tạo truyện tranh nhất quán |
| `infographics/HUONG_DAN_LAY_API_KEY.md` | Lấy API key đúng cách |
| `readme/BAO_CAO_BAI_THI_SO_3.md` | Ví dụ hoàn chỉnh đề 3 (Infographic) |

---

## 🔧 SCRIPTS (SẴN SÀNG DÙNG)

### Kiểm tra & Test
```bash
scripts/check_quota.py          # Kiểm tra API key, quota
scripts/test_connection.py      # Test kết nối các models
```

### Text Generation
```bash
scripts/gen_text_basic.py       # Generate text cơ bản
scripts/gen_text_stream.py      # Generate với streaming
scripts/analyze_image.py        # Phân tích ảnh (vision model)
```

### Image Generation
```bash
scripts/gen_image_single.py             # Tạo 1 ảnh
scripts/gen_image_batch.py              # Tạo nhiều ảnh batch
scripts/gen_image_with_reference.py     # Tạo ảnh nhất quán (có reference)
```

### Audio/TTS
```bash
scripts/gen_audio_tts.py        # Text to speech đơn lẻ
scripts/gen_audio_batch.py      # TTS batch nhiều file
```

**Cách dùng**:
```bash
python scripts/check_quota.py
python scripts/gen_text_basic.py
python scripts/gen_image_single.py "your prompt" output.png
python scripts/analyze_image.py photo.jpg "Mô tả ảnh này"
```

---

## 💡 PROMPTS (COPY NGAY)

### Character Design
```python
from prompts.character_prompts import (
    create_character_sheet_prompt,    # Tạo character sheet
    create_scene_prompt,               # Tạo scene với character
    VIETNAMESE_CHARACTERS,             # Presets nhân vật VN
    ART_STYLES                         # Các art style
)
```

### Story & Content
```python
from prompts.story_prompts import (
    create_comic_script_prompt,        # Kịch bản truyện tranh
    create_infographic_prompt,         # Nội dung infographic
    create_video_script_prompt,        # Script video
    COMIC_THEMES,                      # Themes có sẵn
    INFOGRAPHIC_THEMES
)
```

**File**:
- `prompts/character_prompts.py` - Tạo nhân vật, scenes
- `prompts/story_prompts.py` - Tạo nội dung, scripts

---

## 🛠️ UTILITIES

### Xử lý Ảnh
```python
from utils.image_utils import (
    resize_image,           # Thay đổi kích thước
    crop_image,             # Cắt ảnh
    add_text_to_image,      # Thêm text
    create_grid,            # Ghép ảnh thành grid
    apply_filter,           # Apply filters
    adjust_brightness,      # Điều chỉnh độ sáng
    adjust_contrast,        # Điều chỉnh contrast
    convert_to_pdf,         # Chuyển ảnh thành PDF
    create_thumbnail,       # Tạo thumbnail
    rotate_image,           # Xoay ảnh
    flip_image              # Lật ảnh
)
```

### Quản lý Files
```python
from utils.file_utils import (
    create_project_structure,   # Tạo cấu trúc dự án
    save_metadata,              # Lưu metadata
    load_metadata,              # Đọc metadata
    log_activity,               # Ghi log
    backup_files,               # Backup
    clean_temp_files,           # Dọn dẹp
    list_files_by_extension,    # List files theo extension
    get_file_info,              # Thông tin file
    organize_files_by_date,     # Sắp xếp files theo ngày
    create_manifest             # Tạo manifest
)
```

**File**:
- `utils/image_utils.py` - 12 functions xử lý ảnh
- `utils/file_utils.py` - 10 functions quản lý files

---

## 🎯 THEO LOẠI ĐỀ BÀI

### Đề Bài: TRUYỆN TRANH (Comic)

**Workflow**:
1. Tạo character sheet
   ```bash
   python scripts/gen_image_single.py "$(python -c 'from prompts.character_prompts import create_character_sheet_prompt; print(create_character_sheet_prompt("girl_12yo_student"))')" character.png
   ```

2. Tạo story script
   ```python
   from prompts.story_prompts import create_comic_script_prompt
   script = create_comic_script_prompt("national_day_80")
   ```

3. Generate scenes với reference
   ```bash
   python scripts/gen_image_with_reference.py character.png "scene description" scene1.png
   ```

4. Tạo audio (optional)
   ```bash
   python scripts/gen_audio_batch.py
   ```

5. Ghép PDF
   ```python
   from utils.image_utils import convert_to_pdf
   convert_to_pdf(["scene1.png", "scene2.png"], "comic.pdf")
   ```

**Files cần**:
- `scripts/gen_image_single.py`
- `scripts/gen_image_with_reference.py`
- `prompts/character_prompts.py`
- `prompts/story_prompts.py`
- `utils/image_utils.py`

**Ví dụ hoàn chỉnh**: Xem `comic/` folder

---

### Đề Bài: INFOGRAPHIC

**Workflow**:
1. Generate content
   ```python
   from prompts.story_prompts import create_infographic_prompt
   prompt = create_infographic_prompt("national_celebration")
   ```

2. Tạo nội dung với AI
   ```bash
   python scripts/gen_text_basic.py
   ```
   (Nhập prompt ở bước 1)

3. Code Python tạo infographic
   - Dùng Pillow
   - Xem ví dụ: `infographics/create_advanced_infographic.py`

**Files cần**:
- `scripts/gen_text_basic.py`
- `prompts/story_prompts.py`
- `utils/image_utils.py` (cho text, layout)
- Code tạo infographic (tự viết hoặc dùng example)

**Ví dụ hoàn chỉnh**: 
- `infographics/create_advanced_infographic.py`
- `readme/BAO_CAO_BAI_THI_SO_3.md`

---

### Đề Bài: VIDEO

**Workflow**:
1. Tạo script
   ```python
   from prompts.story_prompts import create_video_script_prompt
   script = create_video_script_prompt("topic", duration=60)
   ```

2. Generate images cho scenes
   ```bash
   python scripts/gen_image_batch.py
   ```

3. Generate audio narration
   ```bash
   python scripts/gen_audio_batch.py
   ```

4. Ghép video với FFmpeg
   (Xem commands trong `CONG_CU_THI_DAU_DAY_DU.md` → Section 9.1)

**Files cần**:
- `scripts/gen_image_batch.py`
- `scripts/gen_audio_batch.py`
- `prompts/story_prompts.py`
- FFmpeg (cài riêng)

**Note**: Video generation với Veo 3 là async, cần API riêng

---

### Đề Bài: TEXT/ARTICLE

**Workflow**:
1. Generate outline
   ```bash
   python scripts/gen_text_basic.py
   ```
   Prompt: "Tạo outline bài viết về [topic]"

2. Generate từng phần
   ```bash
   python scripts/gen_text_basic.py
   ```
   Prompt cho từng section

3. Generate images minh họa (optional)
   ```bash
   python scripts/gen_image_batch.py
   ```

**Files cần**:
- `scripts/gen_text_basic.py`
- `scripts/gen_text_stream.py` (nếu muốn thấy live)
- `prompts/story_prompts.py` (customize)

---

## 🗂️ CẤU TRÚC THƯ MỤC

```
AI_ThucChien/
│
├── 📚 TÀI LIỆU (ĐỌC ĐẦU TIÊN)
│   ├── INDEX_MASTER.md                    ← File này
│   ├── QUICK_START_GUIDE.md               ← Setup 5 phút
│   ├── SUMMARY_FINAL.md                   ← Tổng kết
│   ├── CONG_CU_THI_DAU_DAY_DU.md          ← Copy everything
│   ├── .env.example                       ← Template config
│   └── requirements_minimal.txt           ← Dependencies
│
├── 🔧 SCRIPTS (COPY & RUN)
│   └── scripts/
│       ├── check_quota.py
│       ├── test_connection.py
│       ├── gen_text_basic.py
│       ├── gen_text_stream.py
│       ├── analyze_image.py
│       ├── gen_image_single.py
│       ├── gen_image_batch.py
│       ├── gen_image_with_reference.py
│       ├── gen_audio_tts.py
│       └── gen_audio_batch.py
│
├── 💡 PROMPTS (IMPORT & USE)
│   └── prompts/
│       ├── character_prompts.py           ← Character & scenes
│       └── story_prompts.py               ← Stories & content
│
├── 🛠️ UTILITIES (HELPER FUNCTIONS)
│   └── utils/
│       ├── image_utils.py                 ← 12 image functions
│       └── file_utils.py                  ← 10 file functions
│
└── 📁 OUTPUTS (Kết quả của bạn)
    ├── outputs/
    ├── temp/
    └── backups/
```

---

## 🔍 TÌM NHANH

### "Tôi cần làm gì đầu tiên?"
→ Đọc `QUICK_START_GUIDE.md`

### "Tôi muốn tạo truyện tranh"
→ Xem [Đề Bài: TRUYỆN TRANH](#đề-bài-truyện-tranh-comic)

### "Tôi muốn tạo infographic"
→ Xem [Đề Bài: INFOGRAPHIC](#đề-bài-infographic)

### "Tôi cần prompts tạo nhân vật"
→ `prompts/character_prompts.py`

### "Tôi cần xử lý ảnh (resize, crop, etc.)"
→ `utils/image_utils.py`

### "Script test API có hoạt động không?"
→ `scripts/check_quota.py` và `scripts/test_connection.py`

### "Tôi cần ví dụ hoàn chỉnh"
→ Xem `comic/` và `infographics/` folders

### "Tôi gặp lỗi!"
→ `CONG_CU_THI_DAU_DAY_DU.md` → Section Troubleshooting

---

## ✅ CHECKLIST TRƯỚC THI

### Pre-Competition
- [ ] Đọc `QUICK_START_GUIDE.md`
- [ ] Setup API key trong `.env`
- [ ] Chạy `scripts/check_quota.py` → thành công
- [ ] Chạy `scripts/test_connection.py` → thành công
- [ ] Test 1-2 scripts generate → có output

### During Competition
- [ ] Đọc đề bài kỹ (format, size, requirements)
- [ ] Chọn workflow phù hợp (Comic/Infographic/Video/Text)
- [ ] Copy scripts cần thiết
- [ ] Customize prompts
- [ ] Generate content
- [ ] Check quality
- [ ] Submit!

---

## 📊 TỔNG KẾT SỐ LIỆU

### Files đã tạo
- **Tài liệu**: 5 files hướng dẫn
- **Scripts**: 10 Python scripts sẵn sàng
- **Prompts**: 2 libraries với 100+ prompts
- **Utilities**: 2 modules với 22 functions
- **Config**: .env.example, requirements.txt

### Tổng số dòng code
- **Scripts**: ~1,500 dòng
- **Prompts**: ~800 dòng
- **Utilities**: ~600 dòng
- **Documentation**: ~3,000 dòng
- **TỔNG**: ~5,900 dòng code + docs

### Thời gian tiết kiệm
- Setup từ đầu: ~8-10 giờ
- Với bộ này: ~10-15 phút
- **Tiết kiệm**: 95% thời gian! ⚡

---

## 🎉 KẾT LUẬN

**Bạn đã có:**
✅ Scripts sẵn sàng cho mọi task
✅ Prompts chất lượng cao
✅ Utilities hữu ích
✅ Workflows chuẩn
✅ Documentation đầy đủ

**Bạn chỉ cần:**
1. Setup (5 phút)
2. Chọn workflow phù hợp
3. Copy & customize
4. Run & submit

**→ Sẵn sàng chiến thắng! 🏆**

---

## 📌 QUAN TRỌNG NHẤT

### 3 Files Bạn SẼ DÙNG NHIỀU NHẤT:
1. **`QUICK_START_GUIDE.md`** - Mở mỗi khi bắt đầu
2. **`CONG_CU_THI_DAU_DAY_DU.md`** - Copy scripts/prompts
3. **File này (`INDEX_MASTER.md`)** - Tìm nhanh mọi thứ

### Hotkeys:
- **Cmd+F / Ctrl+F** trong file này → Tìm nhanh
- **Cmd+Click** vào link → Mở file trực tiếp
- **Bookmark** file này → Truy cập nhanh

---

**🚀 Chúc bạn thi thành công!**

_Last updated: 2025-01-24_
_Version: 1.0 Final_
_Total lines: ~6000 lines of code & docs ready for you! 💪_

