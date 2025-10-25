# 🎨 HÀNH TRÌNH 80 NĂM – LÁ CỜ TRONG TIM

## Phiên bản Advanced - Tạo PDF Truyện tranh Chuyên nghiệp

Dựa trên nội dung chuyên nghiệp từ folder `advanced/`, tạo truyện tranh hoàn chỉnh với output PDF format A4.

---

## 📖 Nội Dung Truyện

**Tiêu đề:** HÀNH TRÌNH 80 NĂM – LÁ CỜ TRONG TIM  
**Phụ đề:** Truyện tranh về các hoạt động kỷ niệm 80 năm Quốc khánh 2/9  
**Thông điệp:** Tự hào 80 năm — hiểu, gìn giữ và tiếp nối giá trị "Độc lập – Tự do – Hạnh phúc"

### Nhân Vật Chính

1. **An** - Bé gái Việt Nam 12 tuổi
   - Tóc đen ngang vai
   - Áo thun sáng màu + khoác mỏng
   - Năng động, ánh mắt tò mò

2. **Ông Lâm** - 70 tuổi
   - Tóc bạc ngắn
   - Đeo kính gọng mảnh
   - Áo sơ-mi xanh nhạt, hiền hậu

### Cấu Trúc 8 Trang

1. **Trang Bìa** - An & Ông trước cờ đỏ sao vàng
2. **Buổi Sáng Lịch Sử** - Sáng 2/9, thành phố cờ đỏ
3. **Quảng Trường Trang Nghiêm** - Chào cờ, diễu hành
4. **Triển Lãm Lịch Sử** - Học hỏi về 80 năm qua
5. **Cộng Đồng Đồng Hành** - Thiện nguyện, tình nguyện
6. **Đêm Rực Rỡ** - Concert, xem TV cùng nhau
7. **Lời Hẹn Tương Lai** - An viết nhật ký, bình minh
8. **Credits** - Thông tin đội, cảm ơn

---

## 🚀 Cách Sử Dụng

### 1. Setup API Key

```bash
export THUCCHIEN_API_KEY="sk-your-key-here"
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

Dependencies bao gồm:
- `pillow` - Xử lý hình ảnh
- `pyyaml` - Đọc config
- `openai` - API client
- `reportlab` - Tạo PDF

### 3. Run Script

**Cách 1: Dùng script tự động**
```bash
cd comic
./run_advanced.sh
```

**Cách 2: Run trực tiếp**
```bash
cd comic
python generate_comic_pdf.py
```

**Cách 3: Custom parameters**
```bash
python generate_comic_pdf.py comic_config_advanced.yaml MyComic.pdf output_custom
```

### 4. Check Output

```
output_advanced/
├── panels/                    # Từng panel riêng lẻ
│   ├── p0_panel1.png         # Character sheet
│   ├── p1_panel1.png         # Trang bìa
│   ├── p2_panel1.png         # Page 2 panels
│   └── ...
├── pages/                     # Các trang đã ghép
│   ├── page_00_Character_Sheet.png
│   ├── page_01_Trang_Bìa.png
│   └── ...
└── Hanh_Trinh_80_Nam.pdf     # ✅ FILE PDF CUỐI CÙNG
```

---

## 🎯 Tính Năng Nổi Bật

### 1. Đồng Nhất Nhân Vật 100%
- Sử dụng Nano-banana API (multimodal)
- Character sheet làm reference cho tất cả panels
- An và Ông Lâm nhất quán xuyên suốt

### 2. Layout Chuyên Nghiệp
- **1 panel/page**: Full page spread
- **2 panels/page**: Split ngang
- **3 panels/page**: Split dọc theo chiều
- **4 panels/page**: Grid 2×2

### 3. Output PDF Chuẩn A4
- Kích thước: 210×297mm
- DPI: 300
- Format: PDF chuẩn in ấn
- Compatible với ReportLab

### 4. Prompt Engineering Chuyên Nghiệp
- Dựa trên `comic_dialogue_and_prompts.txt`
- Detailed scene description
- Camera angles và lighting specifications
- Cel-shading comic style consistent

---

## 📋 Config Structure

### YAML Format

```yaml
title: "Tiêu đề truyện"
subtitle: "Phụ đề"
message: "Thông điệp chính"

pages:
  - page: 0
    title: "Character Sheet"
    is_character_sheet: true
    panels:
      - panel: 1
        scene_focus: "Mô tả cảnh"
        setting: "Bối cảnh"
        characters: "MÔ TẢ CHI TIẾT nhân vật"
        style: "character sheet style"
  
  - page: 1
    title: "Trang 1"
    narration: "Lời tường thuật"
    dialogue:
      - character: "An"
        text: "Lời thoại..."
    panels:
      - panel: 1
        scene_focus: "..."
        # Không cần field characters nữa!
```

### Các Field Quan Trọng

| Field | Mô tả | Bắt buộc |
|-------|-------|----------|
| `page` | Số thứ tự trang | ✅ |
| `title` | Tiêu đề trang | ✅ |
| `is_character_sheet` | Đánh dấu character sheet | Character sheet only |
| `is_cover` | Đánh dấu trang bìa | Cover only |
| `is_credits` | Đánh dấu trang credits | Credits only |
| `narration` | Lời tường thuật | ❌ |
| `dialogue` | Đối thoại nhân vật | ❌ |
| `panels` | List các panels | ✅ |

### Panel Configuration

| Field | Mô tả |
|-------|-------|
| `scene_focus` | Chủ thể chính của cảnh |
| `setting` | Bối cảnh, địa điểm |
| `action_mood` | Hành động và tâm trạng |
| `camera` | Góc máy (wide/medium/close-up, angle) |
| `lighting` | Ánh sáng (morning/night/stage lights) |
| `characters` | **CHỈ dùng cho character sheet!** |
| `style` | Phong cách nghệ thuật |

---

## 🔧 Customization

### Thay Đổi Nội Dung

Edit `comic_config_advanced.yaml`:

```yaml
- page: 2
  title: "Trang mới của bạn"
  narration: "Nội dung tường thuật..."
  dialogue:
    - character: "An"
      text: "Lời thoại mới..."
  panels:
    - panel: 1
      scene_focus: "Mô tả cảnh mới"
      # ... các fields khác
```

### Thay Đổi Layout

Trong `generate_comic_pdf.py`, tìm section layout:

```python
if num_panels == 1:
    # Full page
elif num_panels == 2:
    # Top-bottom split
elif num_panels == 3:
    # Three rows
elif num_panels == 4:
    # 2×2 grid
```

### Thay Đổi PDF Output

```python
pdf_path = output_path / output_pdf
pdf = canvas.Canvas(str(pdf_path), pagesize=A4)
# Thay đổi pagesize nếu cần: LETTER, LEGAL, etc.
```

---

## ⚙️ Technical Details

### API Usage

**Model:** `nano-banana` (primary) + `imagen-4` (fallback)

**Workflow:**
1. Generate character sheet → save as reference
2. For each subsequent panel:
   - Send character reference images
   - Send new prompt
   - Model maintains character consistency

**Request Format:**
```python
messages = [
    {"role": "user", "content": [{"type": "image_url", "image_url": {...}}]},
    {"role": "assistant", "content": "..."},
    {"role": "user", "content": "new prompt"}
]
```

### PDF Generation

**Library:** ReportLab  
**Process:**
1. Generate all panels → PNG files
2. Composite panels into pages → PNG files
3. Add pages to PDF → final PDF file

**Benefits:**
- Professional print quality
- Standard A4 format
- Easy to share and print

---

## 📊 Estimated Time & Cost

### Generation Time

| Stage | Time | Notes |
|-------|------|-------|
| Character Sheet | ~30s | 1 panel |
| Cover | ~30s | 1 panel |
| Story Pages (2-4 panels each) | ~1-2 min/page | 6 pages |
| Credits | Instant | Generated locally |
| PDF Assembly | ~10s | All pages |
| **Total** | **~10-15 minutes** | Full comic |

### API Cost Estimate

- Character sheet: 1 call
- Cover: 1 call
- Story pages: ~20 calls (average 3 panels × 6 pages + retry)
- **Total:** ~22 API calls

---

## 💡 Tips & Best Practices

### 1. Character Consistency

✅ **DO:**
- Tạo character sheet chi tiết ở page 0
- Mô tả cụ thể: tóc, mặt, quần áo, phụ kiện
- Giữ nguyên style xuyên suốt

❌ **DON'T:**
- Lặp lại field `characters` ở panels sau page 0
- Thay đổi mô tả nhân vật giữa các panels

### 2. Prompt Engineering

✅ **DO:**
- Specific camera angles: "medium close-up, eye-level"
- Clear lighting: "warm morning sunlight", "stage lights at night"
- Mood descriptions: "joyful", "respectful", "peaceful"

❌ **DON'T:**
- Vague descriptions: "nice scene"
- Conflicting elements: "dark night with bright sun"

### 3. Panel Layout

- **1 panel**: Important moments, covers, establishing shots
- **2 panels**: Dialogue exchanges, before/after
- **3 panels**: Story progression, sequence
- **4 panels**: Complex scenes, montage

### 4. Testing

Start nhỏ trước:
```bash
# Test với 2-3 trang trước
# Edit comic_config_advanced.yaml, comment out pages không cần
python generate_comic_pdf.py
```

---

## 🐛 Troubleshooting

### Error: "THUCCHIEN_API_KEY not set"

```bash
export THUCCHIEN_API_KEY="sk-xxxxx"
# Kiểm tra:
echo $THUCCHIEN_API_KEY
```

### Error: "No image found in response"

- Fallback sẽ tự động dùng `imagen-4`
- Nếu vẫn fail: check API key validity
- Retry mechanism sẽ tự động thử lại 3 lần

### PDF không tạo được

```bash
pip install --upgrade reportlab
# Hoặc
conda install reportlab
```

### Nhân vật không nhất quán

1. Kiểm tra page 0 có `is_character_sheet: true`
2. Mô tả characters càng chi tiết càng tốt
3. Đảm bảo không có field `characters` ở panels sau

### Out of Memory

- Generate từng trang một
- Comment out các pages không cần thiết trong YAML
- Giảm retry count từ 3 xuống 1

---

## 📚 References

- [AI Thực Chiến - Character Consistency](https://docs.thucchien.ai/docs/tips-and-tricks/consistent-character-generation)
- [OpenAI API Documentation](https://platform.openai.com/docs)
- [ReportLab User Guide](https://www.reportlab.com/docs/reportlab-userguide.pdf)

---

## 📝 Credits

Script được phát triển dựa trên:
- Nội dung chuyên nghiệp từ `advanced/comic_dialogue_and_prompts.txt`
- Storyboard reference từ `advanced/comic_storyboard_A4_80nam.pdf`
- Best practices từ tài liệu AI Thực Chiến

---

## 🎓 Workflow Summary

```
1. Character Sheet (Page 0)
   ↓
   [Save as reference images]
   
2. Cover Page (Page 1)
   ↓
   [Use character references]
   
3. Story Pages (Page 2-7)
   ↓
   [Each panel uses character references]
   ↓
   [Composite panels → page images]
   
4. Credits (Page 8)
   ↓
   [Generate locally]
   
5. PDF Assembly
   ↓
   [All pages → PDF file]
   ↓
   ✓ DONE: Hanh_Trinh_80_Nam.pdf
```

---

**Ready? Run the script!**

```bash
export THUCCHIEN_API_KEY="sk-your-key"
cd comic
./run_advanced.sh
```

🎉 Chúc bạn tạo comic thành công!

