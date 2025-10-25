# 🎯 BẮT ĐẦU TẠI ĐÂY - AI THỰC CHIẾN 2025

> **Mục tiêu**: Copy và dùng ngay - không cần code thêm gì!

---

## ⚡ 3 BƯỚC NHANH (5 PHÚT)

### 1️⃣ Setup (2 phút)
```bash
cd /Users/macbook/Library/CloudStorage/OneDrive-Personal/AI_ThucChien

pip install openai requests python-dotenv pillow tqdm pyyaml

echo "THUCCHIEN_API_KEY=sk-your-key-here" > .env
```

### 2️⃣ Test (2 phút)
```bash
python scripts/check_quota.py

python scripts/test_connection.py
```

### 3️⃣ Demo (1 phút)
```bash
python scripts/gen_text_basic.py

python scripts/gen_image_single.py "A beautiful Vietnamese landscape"
```

---

## 📚 TÀI LIỆU CHÍNH

### Đọc theo thứ tự:
1. **File này** - Overview nhanh ← BẠN ĐANG ĐÂY
2. **`QUICK_START_GUIDE.md`** - Hướng dẫn setup chi tiết
3. **`INDEX_MASTER.md`** - Tìm nhanh mọi thứ
4. **`CONG_CU_THI_DAU_DAY_DU.md`** - Copy scripts/prompts

### Khi cần:
- **`SUMMARY_FINAL.md`** - Tổng kết đã có gì
- Các README trong `comic/`, `infographics/` - Ví dụ cụ thể

---

## 🎯 ĐỀ BÀI GÌ? LÀM GÌ?

### 📖 Truyện Tranh (Comic)
```bash
# Tạo character
python scripts/gen_image_single.py "character sheet: Vietnamese girl..." character.png

# Tạo scenes với character nhất quán
python scripts/gen_image_with_reference.py character.png "walking on street" scene1.png
python scripts/gen_image_with_reference.py character.png "talking" scene2.png
```
→ Chi tiết: `INDEX_MASTER.md` → "Đề Bài: TRUYỆN TRANH"

### 🎨 Infographic
```bash
# Generate content với AI
python scripts/gen_text_basic.py

# Sau đó dùng Pillow tạo infographic
# Xem ví dụ: infographics/create_advanced_infographic.py
```
→ Chi tiết: `INDEX_MASTER.md` → "Đề Bài: INFOGRAPHIC"

### 🎬 Video
```bash
# Tạo images
python scripts/gen_image_batch.py

# Tạo audio
python scripts/gen_audio_batch.py

# Ghép video với FFmpeg
```
→ Chi tiết: `INDEX_MASTER.md` → "Đề Bài: VIDEO"

---

## 💡 PROMPTS QUAN TRỌNG

### Tạo nhân vật nhất quán
```python
from prompts.character_prompts import create_character_sheet_prompt

prompt = create_character_sheet_prompt("girl_12yo_student", "anime")

```

### Tạo kịch bản truyện
```python
from prompts.story_prompts import create_comic_script_prompt

script = create_comic_script_prompt("national_day_80")
```

→ Chi tiết: `prompts/character_prompts.py` và `prompts/story_prompts.py`

---

## 🛠️ TOOLS HỮU ÍCH

### Xử lý ảnh
```python
from utils.image_utils import resize_image, crop_image, add_text_to_image, create_grid, convert_to_pdf
```

### Quản lý files
```python
from utils.file_utils import backup_files, log_activity, create_manifest
```

→ Chi tiết: `utils/image_utils.py` (12 functions) và `utils/file_utils.py` (10 functions)

---

## 📁 CẤU TRÚC QUAN TRỌNG

```
AI_ThucChien/
│
├── README_START_HERE.md          ← File này (đọc đầu tiên)
├── QUICK_START_GUIDE.md          ← Setup chi tiết
├── INDEX_MASTER.md               ← Tìm nhanh mọi thứ
├── CONG_CU_THI_DAU_DAY_DU.md     ← Copy everything
│
├── scripts/                      ← 10 scripts sẵn sàng
│   ├── check_quota.py
│   ├── gen_text_basic.py
│   ├── gen_image_single.py
│   ├── gen_image_with_reference.py
│   └── ...
│
├── prompts/                      ← 100+ prompts
│   ├── character_prompts.py
│   └── story_prompts.py
│
└── utils/                        ← 22 utility functions
    ├── image_utils.py
    └── file_utils.py
```

---

## 🔥 CHEAT SHEET

### Check API
```bash
python scripts/check_quota.py
```

### Generate Text
```bash
python scripts/gen_text_basic.py
```

### Generate Image
```bash
python scripts/gen_image_single.py "prompt here" output.png
```

### Generate Image with Reference (Consistent Character)
```bash
python scripts/gen_image_with_reference.py character.png "new scene" output.png
```

### Analyze Image
```bash
python scripts/analyze_image.py photo.jpg "Mô tả ảnh này"
```

### Text to Speech
```bash
python scripts/gen_audio_tts.py "Xin chào" greeting.mp3
```

### Batch Operations
```bash
python scripts/gen_image_batch.py
python scripts/gen_audio_batch.py
```

---

## ❓ CÂU HỎI THƯỜNG GẶP

### Q: Lấy API key ở đâu?
A: https://thucchien.ai → Dashboard → API Keys
   Format: `sk-xxxxxxxx...`

### Q: Làm sao để nhân vật nhất quán?
A: 
1. Tạo character sheet trước
2. Dùng `gen_image_with_reference.py` với character sheet làm reference

### Q: Scripts chạy bị lỗi?
A: 
1. Check API key trong `.env`
2. Chạy `python scripts/test_connection.py`
3. Xem phần Troubleshooting trong `CONG_CU_THI_DAU_DAY_DU.md`

### Q: Tôi muốn customize prompts?
A: Edit file `prompts/character_prompts.py` hoặc `prompts/story_prompts.py`

### Q: Làm sao tạo infographic?
A: 
1. Generate content với `gen_text_basic.py`
2. Code Python với Pillow
3. Xem example: `infographics/create_advanced_infographic.py`

---

## ⚠️ LƯU Ý QUAN TRỌNG

### Trước khi chạy:
✅ API key đã set trong `.env`
✅ Đã cài dependencies: `pip install -r requirements_minimal.txt`
✅ Đã test connection thành công

### Khi chạy:
✅ Thêm delay giữa requests (tránh rate limit)
✅ Backup outputs quan trọng ngay
✅ Check quality trước khi tiếp tục

### Trước khi nộp:
✅ Kiểm tra format/size đúng yêu cầu
✅ Test mở file trên máy khác
✅ Backup trước khi nộp

---

## 🏆 WORKFLOW CHUẨN

### Khi nhận đề bài:
1. **Đọc kỹ đề** (5 phút) - Format? Size? Nội dung?
2. **Chọn workflow** (2 phút) - Comic? Infographic? Video?
3. **Test prompts** (5 phút) - Chạy thử 1-2 samples
4. **Generate content** (60-80% time) - Tạo content chính
5. **Review & polish** (10-15% time) - Kiểm tra, điều chỉnh
6. **Submit** (3 phút) - Nộp bài, confirm

### Tips chiến thắng:
💡 **Quality > Quantity** - 5 panels tốt > 10 panels trung bình
💡 **Consistency** - Dùng reference images cho characters
💡 **Details matter** - Prompts chi tiết = outputs tốt hơn
💡 **Backup often** - Lưu mọi output quan trọng
💡 **Test early** - Phát hiện vấn đề sớm

---

## 🎉 BẠN ĐÃ SẴN SÀNG!

### Đã có:
✅ 10 scripts Python sẵn sàng
✅ 100+ prompts chất lượng cao
✅ 22 utility functions
✅ Workflows cho mọi loại đề
✅ Documentation đầy đủ (~6000 dòng)

### Chỉ cần:
1. ⚡ Setup API (2 phút)
2. 📖 Đọc đề (5 phút)
3. 🎨 Copy & Run (vài phút)
4. 🏆 Win!

---

## 📞 TÌM HIỂU THÊM

| Cần gì? | Xem file nào? |
|---------|---------------|
| Setup nhanh | `QUICK_START_GUIDE.md` |
| Tìm nhanh mọi thứ | `INDEX_MASTER.md` |
| Copy scripts/prompts | `CONG_CU_THI_DAU_DAY_DU.md` |
| Tổng kết có gì | `SUMMARY_FINAL.md` |
| Ví dụ Comic | `comic/README_THUCCHIEN.md` |
| Ví dụ Infographic | `readme/BAO_CAO_BAI_THI_SO_3.md` |
| API Docs | https://docs.thucchien.ai |

---

## 🚀 BẮT ĐẦU NGAY!

```bash
# Bước 1: Setup
pip install -r requirements_minimal.txt
echo "THUCCHIEN_API_KEY=sk-your-key" > .env

# Bước 2: Test
python scripts/check_quota.py

# Bước 3: Tạo đầu tiên!
python scripts/gen_text_basic.py
```

**→ Easy peasy! Bạn đã sẵn sàng chiến thắng! 🎉🏆**

---

_Được tạo: 2025-01-24_
_Mọi thứ bạn cần đều ở đây rồi - chỉ cần bắt đầu! 💪_

