# 🚀 HƯỚNG DẪN NHANH - AI THỰC CHIẾN

## 📋 CHECKLIST 5 PHÚT

### Bước 1: Cài đặt môi trường (2 phút)
```bash
cd /Users/macbook/Library/CloudStorage/OneDrive-Personal/AI_ThucChien

pip install openai requests python-dotenv pillow tqdm pyyaml

cp .env.example .env
```

### Bước 2: Cấu hình API Key (1 phút)
```bash
nano .env
```

Sửa dòng:
```
THUCCHIEN_API_KEY=sk-your-api-key-here
```

Thành API key thực của bạn.

### Bước 3: Test kết nối (1 phút)
```bash
python scripts/check_quota.py

python scripts/test_connection.py
```

### Bước 4: Chạy demo nhanh (1 phút)
```bash
python scripts/gen_text_basic.py

python scripts/gen_image_single.py "A beautiful Vietnamese landscape"
```

---

## 🎯 CÁC LỆNH THƯỜNG DÙNG

### Text Generation
```bash
python scripts/gen_text_basic.py

python scripts/gen_text_stream.py

python scripts/analyze_image.py path/to/image.jpg "Mô tả ảnh này"
```

### Image Generation
```bash
python scripts/gen_image_single.py "your prompt" output.png

python scripts/gen_image_batch.py

python scripts/gen_image_with_reference.py character.png "new scene" output.png
```

### Audio/TTS
```bash
python scripts/gen_audio_tts.py "Xin chào" greeting.mp3

python scripts/gen_audio_batch.py
```

---

## 📝 PROMPTS CẦN NHỚ

### 1. Character Sheet (Tạo nhân vật nhất quán)
```python
from prompts.character_prompts import create_character_sheet_prompt

prompt = create_character_sheet_prompt("girl_12yo_student", "anime")
```

### 2. Scene với Character Reference
```python
from prompts.character_prompts import create_scene_prompt

prompt = create_scene_prompt("walking_street", "anime")
```

### 3. Story Script
```python
from prompts.story_prompts import create_comic_script_prompt

prompt = create_comic_script_prompt("national_day_80")
```

---

## 🏆 WORKFLOW CHUẨN CHO CUỘC THI

### Đề bài: Truyện tranh

**Bước 1**: Tạo character sheet
```bash
python scripts/gen_image_single.py "$(python -c 'from prompts.character_prompts import create_character_sheet_prompt; print(create_character_sheet_prompt("girl_12yo_student"))')" character_sheet.png
```

**Bước 2**: Tạo story script
```python
from prompts.story_prompts import create_comic_script_prompt
prompt = create_comic_script_prompt("national_day_80")
```

**Bước 3**: Generate các scenes với reference
```bash
python scripts/gen_image_with_reference.py character_sheet.png "scene 1 description" scene1.png
python scripts/gen_image_with_reference.py character_sheet.png "scene 2 description" scene2.png
```

**Bước 4**: Tạo audio (optional)
```bash
python scripts/gen_audio_batch.py
```

**Bước 5**: Ghép thành PDF/video (dùng tools có sẵn)

---

### Đề bài: Infographic

**Bước 1**: Generate content
```python
from prompts.story_prompts import create_infographic_prompt
prompt = create_infographic_prompt("national_celebration")
```

**Bước 2**: Tạo nội dung với AI
```bash
python scripts/gen_text_basic.py
```

**Bước 3**: Tạo infographic với Pillow hoặc tool khác

---

### Đề bài: Video

**Bước 1**: Tạo script
```python
from prompts.story_prompts import create_video_script_prompt
script = create_video_script_prompt("AI trong Giáo dục", 60)
```

**Bước 2**: Generate hình ảnh cho từng scene
```bash
python scripts/gen_image_batch.py
```

**Bước 3**: Generate audio narration
```bash
python scripts/gen_audio_batch.py
```

**Bước 4**: Ghép video với FFmpeg hoặc tool khác

---

## ⚠️ LƯU Ý QUAN TRỌNG

### Rate Limiting
- Thêm `time.sleep(2)` giữa các requests
- Dùng batch scripts có sẵn delay

### Error Handling
- Luôn có retry mechanism
- Kiểm tra output trước khi tiếp tục

### Quality Check
- Test prompts với 1-2 samples trước
- Kiểm tra consistency của characters
- Verify resolution/format output

### Backup
```bash
cp -r outputs outputs_backup_$(date +%Y%m%d_%H%M%S)
```

---

## 🆘 TROUBLESHOOTING

### Lỗi: "API key not valid"
→ Kiểm tra file `.env`, đảm bảo key có format `sk-...`

### Lỗi: "Rate limit exceeded"
→ Tăng `time.sleep()` trong scripts, hoặc đợi vài phút

### Lỗi: "Model not found"
→ Kiểm tra tên model trong `test_connection.py`

### Character không nhất quán
→ Dùng `gen_image_with_reference.py` với character sheet làm reference

### Output quality thấp
→ Thêm chi tiết vào prompt: "high quality, detailed, professional"

---

## 📞 TÀI LIỆU THAM KHẢO

- **File tổng hợp**: `CONG_CU_THI_DAU_DAY_DU.md`
- **API Docs**: https://docs.thucchien.ai/docs/user-guide
- **Competition**: https://thucchien.ai

---

**Chúc bạn thi thành công! 🎉**

_Mọi thứ đã sẵn sàng - chỉ cần copy và run!_

