# Google Comic Generator

Script tự động sinh truyện tranh và TTS sử dụng 100% Google APIs:
- **Gemini 2.5 Flash Image** để sinh ảnh panel
- **Google Cloud Text-to-Speech** để tạo giọng đọc tiếng Việt

## Chuẩn Bị

### 1. API Keys

```bash
export GEMINI_API_KEY="AIzaSyAYl_wQM8yMHUL-jZg2zuiq-XwmyA88Ye0"
```

### 2. Google Cloud TTS (nếu dùng)

```bash
gcloud auth application-default login
```

### 3. Cài đặt dependencies

```bash
conda activate <your_env>
pip install -r requirements.txt
```

## Sử Dụng

### Chạy với config mặc định

```bash
python generate_comic_google.py
```

### Chỉ định config file và output directory

```bash
python generate_comic_google.py comic_config.yaml output
```

## Cấu Trúc Config (YAML)

```yaml
enable_tts: true

pages:
  - page: 1
    title: "Tiêu đề trang"
    narration: "Văn bản narration cho TTS"
    panels:
      - panel: 1
        scene_focus: "Mô tả cảnh chính"
        setting: "Bối cảnh Việt Nam"
        action_mood: "Hành động và tâm trạng"
        camera: "medium shot, eye-level"
        lighting: "warm morning light"
        characters: "Mô tả nhân vật"
        style: "clean cel-shading comic style..."
```

## Các Tham Số Panel

| Tham số | Mô tả | Ví dụ |
|---------|-------|-------|
| `scene_focus` | Chủ thể chính của cảnh | "An and Grandpa walking" |
| `setting` | Bối cảnh Việt Nam | "Vietnamese street with flags" |
| `action_mood` | Hành động + cảm xúc | "Peaceful walk, curious" |
| `camera` | Cỡ cảnh, góc máy | "medium two-shot, eye-level" |
| `lighting` | Ánh sáng, màu sắc | "warm morning sunlight" |
| `characters` | Mô tả chi tiết nhân vật | "An: 12y, black hair; Lam: 70y, glasses" |
| `style` | Phong cách nghệ thuật | "clean cel-shading, A4 vertical, no text" |

## Output Structure

```
output/
  ├── panels/           # Từng panel riêng lẻ (.png)
  ├── pages/            # Các trang hoàn chỉnh (.png, 300dpi)
  └── audio/            # File TTS (.mp3)
```

## Tips

### Giữ nhất quán nhân vật

Tạo character sheet trước:

```yaml
  - page: 0
    title: "Character Sheet"
    panels:
      - panel: 1
        scene_focus: "Character reference sheet"
        characters: "An: Vietnamese girl, 12 years old, shoulder-length black hair, light jacket; Grandpa Lam: 70 years old, thin-frame glasses, kind smile"
        style: "character design reference, multiple angles, clean cel-shading"
```

### Tối ưu prompt cho Gemini Image

- ✅ Hỗ trợ tiếng Việt trong prompt
- ✅ Mô tả cụ thể: camera angle, lighting, mood
- ✅ Nhắc "no text, no logos" để tránh chữ ngẫu nhiên
- ✅ "A4 vertical" hoặc "portrait orientation" cho layout dọc
- ✅ "clean cel-shading comic style" cho phong cách truyện tranh

### TTS Voice Options

- `vi-VN-Neural2-A`: Giọng nữ (mặc định)
- `vi-VN-Neural2-B`: Giọng nam
- `vi-VN-Neural2-C`: Giọng nam trẻ
- `vi-VN-Neural2-D`: Giọng nữ trẻ

Thay đổi trong code:

```python
generator.generate_tts(narration, audio_path, voice_name="vi-VN-Neural2-B")
```

## Troubleshooting

### Lỗi: "GEMINI_API_KEY not set"

```bash
export GEMINI_API_KEY="your_key_here"
```

### Lỗi TTS: "Failed to get gcloud token"

```bash
gcloud auth application-default login
gcloud auth application-default print-access-token
```

### Ảnh không đúng ý

- Điều chỉnh prompt trong YAML
- Thêm chi tiết về camera angle, lighting
- Chỉ định rõ characters từ character sheet

## API Endpoints

- **Gemini Image**: `https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-image:generateContent`
- **TTS**: `https://texttospeech.googleapis.com/v1/text:synthesize`

## License

MIT

