STORY_STRUCTURE_TEMPLATE = """
Tạo kịch bản truyện tranh {num_pages} trang về chủ đề: {theme}

Thông tin cốt truyện:
- Nhân vật chính: {main_characters}
- Độ tuổi độc giả: {target_age}
- Thông điệp: {message}
- Phong cách: {style}

Yêu cầu cấu trúc:
1. Trang 1-2: MỞ ĐẦU
   - Giới thiệu nhân vật và hoàn cảnh
   - Tạo điểm nhấn thu hút
   
2. Trang 3-{mid_page}: PHÁT TRIỂN
   - Khai thác câu chuyện chính
   - Xây dựng tình huống, mâu thuẫn (nếu có)
   
3. Trang {climax_page}: CAO TRÀO
   - Điểm nhấn cảm xúc mạnh nhất
   
4. Trang {end_pages}: KẾT THÚC
   - Giải quyết câu chuyện
   - Thông điệp rõ ràng
   - Kết thúc ấn tượng

Yêu cầu từng trang:
- Mỗi trang: 2-4 panel
- Mỗi panel bao gồm:
  * Scene description (mô tả cảnh)
  * Character action (hành động nhân vật)
  * Dialogue (đối thoại, nếu có)
  * Camera angle (góc máy)
  * Mood/Lighting (tâm trạng/ánh sáng)

Format trả về:
---
PAGE 1: [Tiêu đề trang]

Panel 1:
- Scene: [Mô tả chi tiết]
- Action: [Hành động]
- Dialogue: [Lời thoại]
- Camera: [Góc máy]
- Mood: [Tâm trạng]

Panel 2:
...

---
PAGE 2: [Tiêu đề trang]
...

Lưu ý:
- Ngôn ngữ: Tiếng Việt
- Dialogue tự nhiên, phù hợp lứa tuổi
- Cân bằng giữa hình ảnh và text
- Mỗi panel phải có mục đích rõ ràng trong cốt truyện
"""

INFOGRAPHIC_CONTENT_TEMPLATE = """
Tạo nội dung hoàn chỉnh cho Infographic về chủ đề: {topic}

Thông tin:
- Kích thước: {size}
- Mục đích: {purpose}
- Đối tượng: {audience}
- Phong cách: {style}

Yêu cầu cấu trúc:

1. HEADER (Đầu trang):
   - Tiêu đề chính: Ngắn gọn, hấp dẫn, tối đa 10 từ
   - Phụ đề: Mô tả ngắn gọn nội dung, 1-2 câu

2. MAIN CONTENT (5-7 phần):
   Mỗi phần bao gồm:
   - Tiêu đề phần (3-5 từ)
   - Icon/Symbol gợi ý
   - 3-5 điểm chính (mỗi điểm 5-10 từ)
   - Số liệu/thống kê (nếu có)

3. STATISTICS (Nếu có):
   - 5-8 số liệu nổi bật
   - Mỗi số liệu: Con số + Mô tả ngắn

4. VISUAL ELEMENTS:
   - Màu sắc chủ đạo (3-4 màu)
   - Biểu tượng/icon phù hợp
   - Loại chart/graph (nếu có)

5. FOOTER:
   - Nguồn tham khảo
   - Contact/Website
   - Logo/Branding

Format trả về JSON:
{{
  "title": "...",
  "subtitle": "...",
  "color_scheme": ["#color1", "#color2", "#color3"],
  "sections": [
    {{
      "title": "...",
      "icon": "...",
      "color": "#...",
      "content": [
        "Điểm 1...",
        "Điểm 2...",
        "Điểm 3..."
      ],
      "stat": "Con số + đơn vị"
    }}
  ],
  "key_statistics": [
    {{"number": "100+", "label": "Mô tả"}},
    {{"number": "80%", "label": "Mô tả"}}
  ],
  "footer": {{
    "sources": ["nguồn 1", "nguồn 2"],
    "contact": "...",
    "note": "..."
  }}
}}

Lưu ý:
- Ngôn ngữ: {language}
- Thông tin chính xác, có nguồn gốc
- Dễ đọc, dễ hiểu
- Trình bày logic, mạch lạc
"""

VIDEO_SCRIPT_TEMPLATE = """
Tạo kịch bản video ngắn về: {topic}

Thông tin:
- Thời lượng: {duration} giây
- Platform: {platform}
- Mục đích: {purpose}
- Phong cách: {style}

Cấu trúc 3 phần:

1. HOOK (0-5 giây):
   - Thu hút người xem ngay lập tức
   - Câu hỏi provocative HOẶC statement shocking HOẶC visual stunning
   
2. MAIN CONTENT (5-{end_content} giây):
   - Nội dung chính, rõ ràng, súc tích
   - 3-5 điểm chính
   - Mỗi điểm: 5-10 giây
   - Visual hấp dẫn, động
   
3. OUTRO ({end_content}-{duration} giây):
   - Tổng kết nhanh
   - Call-to-action rõ ràng
   - Branding/contact

Mỗi phân cảnh (scene) bao gồm:
- Time: [start-end]
- Visual: [Mô tả hình ảnh chi tiết - camera, action, effects]
- Audio: [Lồng tiếng/narration - script đầy đủ]
- Text on screen: [Chữ hiển thị - nếu có]
- Transition: [Chuyển cảnh - cut, fade, zoom, etc.]

Format trả về:
---
SCENE 1 - HOOK (0-5s)
Visual: [Mô tả chi tiết...]
Audio: "[Script đầy đủ...]"
Text: "[Chữ hiển thị]"
Transition: [Fade to black]

SCENE 2 - INTRO (5-10s)
...

SCENE N - OUTRO ({end}-{duration}s)
...
---

SUMMARY:
- Total scenes: [số]
- Key message: [thông điệp chính]
- CTA: [call-to-action]

Lưu ý:
- Ngôn ngữ: {language}
- Tempo nhanh, năng động (phù hợp {platform})
- Visual descriptions rất chi tiết để có thể visualize
- Audio script tự nhiên, dễ nghe
- Sync chặt chẽ giữa visual, audio, text
"""

COMIC_THEMES = {
    "national_day_80": {
        "theme": "Kỷ niệm 80 năm Quốc khánh Việt Nam (2/9/1945 - 2/9/2025)",
        "main_characters": "An (nữ, 12 tuổi) và Ông Lâm (70 tuổi)",
        "target_age": "8-14 tuổi",
        "message": "Tự hào lịch sử dân tộc, trân trọng hòa bình, hướng đến tương lai",
        "style": "Anime/comic style, ấm áp, cảm động",
        "num_pages": 8
    },
    
    "ai_future": {
        "theme": "AI và Tương lai của Giáo dục Việt Nam",
        "main_characters": "Minh (nam, 16 tuổi, học sinh) và Cô An (28 tuổi, giáo viên công nghệ)",
        "target_age": "12-18 tuổi",
        "message": "AI là công cụ hỗ trợ học tập, không thay thế con người",
        "style": "Modern, tech-inspired, vibrant colors",
        "num_pages": 6
    },
    
    "environment": {
        "theme": "Bảo vệ Môi trường - Hành động từ hôm nay",
        "main_characters": "Nhóm 4 bạn học sinh (12-14 tuổi)",
        "target_age": "10-15 tuổi",
        "message": "Mỗi hành động nhỏ góp phần bảo vệ Trái đất",
        "style": "Bright, optimistic, nature-inspired",
        "num_pages": 6
    }
}

INFOGRAPHIC_THEMES = {
    "national_celebration": {
        "topic": "Tổng kết các hoạt động kỷ niệm 80 năm Quốc khánh 2/9/2025",
        "size": "2m x 1m (7874 x 3937 pixels, 150 DPI)",
        "purpose": "Tổng hợp và trình bày các hoạt động kỷ niệm trên toàn quốc",
        "audience": "Công chúng, mọi lứa tuổi",
        "style": "Trang trọng, patriotic, sử dụng màu cờ Việt Nam",
        "language": "Tiếng Việt"
    },
    
    "tech_trends": {
        "topic": "Xu hướng Công nghệ 2025",
        "size": "A3 landscape",
        "purpose": "Giới thiệu các xu hướng công nghệ mới nhất",
        "audience": "Doanh nghiệp, người làm công nghệ",
        "style": "Modern, tech-inspired, bold colors",
        "language": "Tiếng Việt"
    }
}

def create_comic_script_prompt(theme_key="national_day_80"):
    theme_data = COMIC_THEMES.get(theme_key, COMIC_THEMES["national_day_80"])
    
    num_pages = theme_data["num_pages"]
    mid_page = num_pages // 2
    climax_page = num_pages - 2
    end_pages = f"{num_pages-1}-{num_pages}"
    
    return STORY_STRUCTURE_TEMPLATE.format(
        num_pages=num_pages,
        theme=theme_data["theme"],
        main_characters=theme_data["main_characters"],
        target_age=theme_data["target_age"],
        message=theme_data["message"],
        style=theme_data["style"],
        mid_page=mid_page,
        climax_page=climax_page,
        end_pages=end_pages
    )

def create_infographic_prompt(theme_key="national_celebration"):
    theme_data = INFOGRAPHIC_THEMES.get(theme_key, INFOGRAPHIC_THEMES["national_celebration"])
    
    return INFOGRAPHIC_CONTENT_TEMPLATE.format(
        topic=theme_data["topic"],
        size=theme_data["size"],
        purpose=theme_data["purpose"],
        audience=theme_data["audience"],
        style=theme_data["style"],
        language=theme_data["language"]
    )

def create_video_script_prompt(topic, duration=60, platform="YouTube", language="Tiếng Việt"):
    end_content = duration - 10
    
    return VIDEO_SCRIPT_TEMPLATE.format(
        topic=topic,
        duration=duration,
        platform=platform,
        purpose="Educational and entertaining",
        style="Dynamic, engaging, professional",
        end_content=end_content,
        language=language
    )

if __name__ == "__main__":
    print("=== COMIC SCRIPT PROMPT ===\n")
    print(create_comic_script_prompt("national_day_80")[:500])
    
    print("\n\n=== INFOGRAPHIC PROMPT ===\n")
    print(create_infographic_prompt("national_celebration")[:500])
    
    print("\n\n=== VIDEO SCRIPT PROMPT ===\n")
    print(create_video_script_prompt("AI trong Giáo dục", 30, "TikTok")[:500])

