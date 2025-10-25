import google.generativeai as genai
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import json
import base64
import requests
import os
from io import BytesIO
import math

API_KEY = "AIzaSyAYl_wQM8yMHUL-jZg2zuiq-XwmyA88Ye0"
genai.configure(api_key=API_KEY)

WIDTH = 7874
HEIGHT = 3937
DPI = 100

def generate_image_with_gemini_vietnamese(prompt_vietnamese, output_filename, aspect_ratio="16:9"):
    url = "https://generativelanguage.googleapis.com/v1beta/models/imagen-4.0-generate-001:predict"
    headers = {
        "x-goog-api-key": API_KEY,
        "Content-Type": "application/json"
    }
    
    data = {
        "instances": [{"prompt": prompt_vietnamese}],
        "parameters": {
            "sampleCount": 1,
            "aspectRatio": aspect_ratio,
            "language": "vi"
        }
    }
    
    try:
        print(f"   🎨 Tạo ảnh: {prompt_vietnamese[:80]}...")
        response = requests.post(url, headers=headers, json=data, timeout=60)
        
        if response.status_code == 200:
            result = response.json()
            if 'predictions' in result and len(result['predictions']) > 0:
                image_base64 = result['predictions'][0].get('bytesBase64Encoded', '')
                if image_base64:
                    image_data = base64.b64decode(image_base64)
                    img = Image.open(BytesIO(image_data))
                    img.save(output_filename)
                    print(f"   ✅ Đã lưu: {output_filename}")
                    return img
        
        print(f"   ⚠️ Không tạo được ảnh, dùng placeholder")
        return None
    except Exception as e:
        print(f"   ❌ Lỗi: {e}")
        return None

def draw_shadow_box(draw, xy, radius, fill_color, shadow_offset=10):
    x1, y1, x2, y2 = xy
    
    shadow_xy = (x1 + shadow_offset, y1 + shadow_offset, x2 + shadow_offset, y2 + shadow_offset)
    draw_rounded_rectangle(draw, shadow_xy, radius, '#00000030')
    
    draw_rounded_rectangle(draw, xy, radius, fill_color)

def draw_rounded_rectangle(draw, xy, radius, fill):
    x1, y1, x2, y2 = xy
    draw.rectangle([x1 + radius, y1, x2 - radius, y2], fill=fill)
    draw.rectangle([x1, y1 + radius, x2, y2 - radius], fill=fill)
    draw.pieslice([x1, y1, x1 + radius * 2, y1 + radius * 2], 180, 270, fill=fill)
    draw.pieslice([x2 - radius * 2, y1, x2, y1 + radius * 2], 270, 360, fill=fill)
    draw.pieslice([x1, y2 - radius * 2, x1 + radius * 2, y2], 90, 180, fill=fill)
    draw.pieslice([x2 - radius * 2, y2 - radius * 2, x2, y2], 0, 90, fill=fill)

def draw_decorative_border(draw, xy, width, color):
    x1, y1, x2, y2 = xy
    for i in range(width):
        draw.rectangle([x1 + i, y1 + i, x2 - i, y2 - i], outline=color, width=1)

def wrap_text(text, font, max_width, draw):
    lines = []
    words = text.split()
    current_line = []
    
    for word in words:
        test_line = ' '.join(current_line + [word])
        bbox = draw.textbbox((0, 0), test_line, font=font)
        width = bbox[2] - bbox[0]
        
        if width <= max_width:
            current_line.append(word)
        else:
            if current_line:
                lines.append(' '.join(current_line))
            current_line = [word]
    
    if current_line:
        lines.append(' '.join(current_line))
    
    return lines

def create_ultra_premium_infographic():
    print("=" * 100)
    print("🌟 TẠO INFOGRAPHIC ULTRA PREMIUM - BỐ CỤC CHUYÊN NGHIỆP")
    print("🇻🇳 Sử dụng PROMPT TIẾNG VIỆT cho Gemini Imagen-4")
    print("=" * 100)
    print()
    
    img = Image.new('RGB', (WIDTH, HEIGHT), color='#FFFFFF')
    draw = ImageDraw.Draw(img)
    
    try:
        title_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 240)
        subtitle_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 130)
        header_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 95)
        body_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 72)
        small_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 62)
        stat_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 140)
        label_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 70)
    except:
        print("⚠️ Không tìm thấy font")
        title_font = ImageFont.load_default()
        subtitle_font = header_font = body_font = small_font = stat_font = label_font = title_font
    
    print("📸 Bước 1: Tạo hình ảnh với prompt TIẾNG VIỆT...")
    print()
    
    images = {}
    prompts_tieng_viet = {
        "dieu_binh": "Lễ diễu binh quốc khánh Việt Nam tại Quảng trường Ba Đình, Hà Nội, góc nhìn từ trên cao, hàng nghìn chiến sĩ xếp hàng ngay ngắn, cờ đỏ sao vàng, lễ kỷ niệm trọng đại, chân thực, nhiếp ảnh chuyên nghiệp, tỷ lệ 16:9",
        "van_hoa": "Biểu diễn văn hóa truyền thống Việt Nam, các nghệ sĩ mặc áo dài rực rỡ, sân khấu đầy màu sắc, đèn lồng, không khí lễ hội, kỷ niệm quốc khánh, chân thực, nhiếp ảnh sự kiện chuyên nghiệp, 16:9",
        "quoc_te": "Lễ kỷ niệm của người Việt Nam ở nước ngoài, mọi người vẫy cờ Việt Nam, tình hữu nghị quốc tế, sự kiện ngoại giao, tòa nhà hiện đại, chân thực, 16:9",
        "thien_nguyen": "Tình nguyện viên Việt Nam giúp đỡ cựu chiến binh cao tuổi, khoảnh khắc cảm động, lòng biết ơn, hoạt động cộng đồng, ánh sáng ấm áp, chân thực, phong cách phóng sự, 16:9",
        "broadcast": "Studio truyền hình Việt Nam, phóng viên chuyên nghiệp, thiết bị hiện đại, đài truyền hình quốc gia VTV, chân thực, nhiếp ảnh chuyên nghiệp, 16:9"
    }
    
    for key, prompt in prompts_tieng_viet.items():
        img_file = f"/Users/macbook/Library/CloudStorage/OneDrive-Personal/AI_ThucChien/ultra_ai_{key}.png"
        
        if os.path.exists(img_file):
            print(f"   ♻️  Sử dụng ảnh có sẵn: {key}")
            images[key] = Image.open(img_file)
        else:
            generated_img = generate_image_with_gemini_vietnamese(prompt, img_file)
            if generated_img:
                images[key] = generated_img
        
        if key not in images:
            old_file = f"/Users/macbook/Library/CloudStorage/OneDrive-Personal/AI_ThucChien/ai_image_{key}.png"
            if os.path.exists(old_file):
                print(f"   ♻️  Dùng ảnh cũ: {key}")
                images[key] = Image.open(old_file)
        print()
    
    print("🎨 Bước 2: Thiết kế layout ULTRA PREMIUM...")
    print()
    
    for i in range(0, HEIGHT, 200):
        ratio = i / HEIGHT
        r = int(245 + (255 - 245) * ratio)
        g = int(248 + (255 - 248) * ratio)
        b = int(250 + (255 - 250) * ratio)
        draw.rectangle([(0, i), (WIDTH, i + 200)], fill=(r, g, b))
    
    y_pos = 120
    header_height = 700
    
    header_gradient = Image.new('RGB', (WIDTH, header_height), '#DA251D')
    header_draw = ImageDraw.Draw(header_gradient)
    for i in range(header_height):
        ratio = i / header_height
        r = int(218 - (218 - 180) * ratio)
        g = int(37 - (37 - 25) * ratio)
        b = int(29 - (29 - 20) * ratio)
        header_draw.line([(0, i), (WIDTH, i)], fill=(r, g, b))
    
    img.paste(header_gradient, (0, y_pos))
    
    draw.rectangle([(0, y_pos + header_height), (WIDTH, y_pos + header_height + 80)], fill='#FFCD00')
    
    star_positions = []
    for i in range(7):
        x = WIDTH // 8 * (i + 1)
        y = y_pos + 350
        star_positions.append((x, y))
    
    for sx, sy in star_positions:
        points = []
        for i in range(5):
            angle = i * 144 - 90
            x = sx + math.cos(math.radians(angle)) * 85
            y = sy + math.sin(math.radians(angle)) * 85
            points.append((x, y))
        draw.polygon(points, fill='#FFCD00', outline='#FFFFFF', width=3)
    
    title_text = "KỶ NIỆM 80 NĂM QUỐC KHÁNH"
    bbox = draw.textbbox((0, 0), title_text, font=title_font)
    title_width = bbox[2] - bbox[0]
    
    for offset in [(4, 4), (-4, -4), (4, -4), (-4, 4)]:
        draw.text(((WIDTH - title_width) // 2 + offset[0], y_pos + 180 + offset[1]), 
                 title_text, fill='#FFFFFF', font=title_font)
    draw.text(((WIDTH - title_width) // 2, y_pos + 180), title_text, 
              fill='#FFCD00', font=title_font)
    
    subtitle_text = "2/9/1945 - 2/9/2025: Tám Mươi Năm Vẻ Vang"
    bbox = draw.textbbox((0, 0), subtitle_text, font=subtitle_font)
    subtitle_width = bbox[2] - bbox[0]
    draw.text(((WIDTH - subtitle_width) // 2, y_pos + 480), subtitle_text, 
              fill='#FFFFFF', font=subtitle_font, stroke_width=2, stroke_fill='#FFCD00')
    
    y_pos = 1000
    margin = 200
    
    intro_box_height = 280
    draw_shadow_box(draw, (margin, y_pos, WIDTH - margin, y_pos + intro_box_height), 
                   40, '#F8F9FA', shadow_offset=15)
    
    draw_decorative_border(draw, (margin, y_pos, WIDTH - margin, y_pos + intro_box_height), 
                          3, '#DA251D')
    
    intro_text = "Ngày 2 tháng 9 năm 1945 đánh dấu mốc son chói lọi trong lịch sử dân tộc Việt Nam khi Chủ tịch Hồ Chí Minh đọc Tuyên ngôn Độc lập, khai sinh nước Việt Nam Dân chủ Cộng hòa. Trải qua 80 năm xây dựng và phát triển, đất nước ta đã vượt qua muôn vàn thử thách, giành được những thắng lợi vĩ đại."
    intro_lines = wrap_text(intro_text, body_font, WIDTH - 2 * margin - 150, draw)
    intro_y = y_pos + 70
    for line in intro_lines:
        draw.text((margin + 75, intro_y), line, fill='#2C3E50', font=body_font)
        intro_y += 85
    
    y_pos += intro_box_height + 100
    
    sections = [
        {
            "title": "🏛️ LỄ DIỄU BINH TRỌNG ĐẠI",
            "subtitle": "Quảng trường Ba Đình, Hà Nội",
            "content": "Sáng ngày 2/9/2025, Lễ kỷ niệm và diễu binh diễn ra tại Quảng trường Ba Đình với sự tham gia của hơn 100.000 người dân, cán bộ, chiến sĩ và đại biểu quốc tế. Các lực lượng vũ trang trình diễn khí tài hiện đại, thể hiện sức mạnh quốc phòng.",
            "image_key": "dieu_binh",
            "color": "#0066CC",
            "accent": "#004C99"
        },
        {
            "title": "📺 CHƯƠNG TRÌNH ĐẶC BIỆT VOV",
            "subtitle": "80 Giờ Hành Trình Vĩ Đại",
            "content": "Đài Tiếng nói Việt Nam thực hiện chương trình chính luận đặc biệt kéo dài 80 giờ liên tục, tái hiện từng chặng đường lịch sử hào hùng qua lời kể, tư liệu quý và phỏng vấn các nhân chứng lịch sử.",
            "image_key": "broadcast",
            "color": "#00994D",
            "accent": "#006633"
        },
        {
            "title": "🎭 VĂN HÓA NGHỆ THUẬT",
            "subtitle": "Trên Cả Nước",
            "content": "Hàng trăm chương trình văn hóa nghệ thuật phong phú diễn ra: triển lãm ảnh và hiện vật lịch sử, biểu diễn ca nhạc dân tộc, múa hát truyền thống, lễ hội văn hóa. Các di tích được tôn tạo, chiếu sáng đặc biệt.",
            "image_key": "van_hoa",
            "color": "#9933CC",
            "accent": "#662299"
        },
        {
            "title": "🌏 LAN TỎA QUỐC TẾ",
            "subtitle": "Người Việt Năm Châu",
            "content": "Các cơ quan đại diện Việt Nam tại hơn 100 quốc gia tổ chức hoạt động kỷ niệm đa dạng: giao lưu văn hóa, triển lãm ảnh, hội thảo quốc tế, gặp gỡ cộng đồng người Việt Nam ở nước ngoài.",
            "image_key": "quoc_te",
            "color": "#FF6600",
            "accent": "#CC5200"
        },
        {
            "title": "❤️ UỐNG NƯỚC NHỚ NGUỒN",
            "subtitle": "Tri Ân Công Ơn",
            "content": "Hàng nghìn hoạt động tri ân các gia đình liệt sĩ, thương binh, người có công: tặng quà, sửa chữa nhà tình nghĩa, khám bệnh miễn phí. Phong trào thể hiện truyền thống 'Đền ơn đáp nghĩa' của dân tộc.",
            "image_key": "thien_nguyen",
            "color": "#CC0066",
            "accent": "#990044"
        }
    ]
    
    cols = 2
    section_width = (WIDTH - 3 * margin) // cols
    section_height = 550
    
    for idx, section in enumerate(sections):
        row = idx // cols
        col = idx % cols
        
        x_start = margin + col * (section_width + margin)
        y_start = y_pos + row * (section_height + 80)
        
        draw_shadow_box(draw, (x_start, y_start, x_start + section_width, y_start + section_height),
                       35, section["color"], shadow_offset=12)
        
        draw.rectangle([(x_start, y_start), (x_start + section_width, y_start + 120)],
                      fill=section["accent"])
        
        draw.text((x_start + 60, y_start + 30), section["title"], 
                 fill='#FFFFFF', font=header_font)
        
        draw.text((x_start + 60, y_start + 150), section["subtitle"], 
                 fill='#FFCD00', font=small_font, stroke_width=1, stroke_fill='#FFFFFF')
        
        if section["image_key"] in images:
            img_obj = images[section["image_key"]]
            img_resized = img_obj.resize((section_width - 120, 280), Image.Resampling.LANCZOS)
            
            mask = Image.new('L', img_resized.size, 0)
            mask_draw = ImageDraw.Draw(mask)
            mask_draw.rounded_rectangle([(0, 0), img_resized.size], radius=15, fill=255)
            
            img.paste(img_resized, (x_start + 60, y_start + 210), mask)
        
    total_rows = (len(sections) + cols - 1) // cols
    stats_y = y_pos + total_rows * (section_height + 80) + 100
    
    stats_height = 950
    stats_bg = Image.new('RGB', (WIDTH, stats_height), '#F0F4F8')
    stats_draw = ImageDraw.Draw(stats_bg)
    for i in range(stats_height):
        ratio = i / stats_height
        r = int(240 + (230 - 240) * ratio)
        g = int(244 + (238 - 244) * ratio)
        b = int(248 + (245 - 248) * ratio)
        stats_draw.line([(0, i), (WIDTH, i)], fill=(r, g, b))
    
    img.paste(stats_bg, (0, stats_y))
    
    stats_title = "📊 THỐNG KÊ NỔI BẬT"
    bbox = draw.textbbox((0, 0), stats_title, font=subtitle_font)
    stats_title_width = bbox[2] - bbox[0]
    
    title_box_width = stats_title_width + 200
    title_box_x1 = (WIDTH - title_box_width) // 2
    title_box_y1 = stats_y + 70
    
    draw_shadow_box(draw, (title_box_x1, title_box_y1, title_box_x1 + title_box_width, 
                          title_box_y1 + 150), 40, '#DA251D', shadow_offset=10)
    
    draw.text(((WIDTH - stats_title_width) // 2, stats_y + 100), stats_title, 
             fill='#FFFFFF', font=subtitle_font)
    
    stats_data = [
        {"number": "63/63", "label": "Tỉnh thành", "detail": "Tổ chức kỷ niệm", "icon": "🏙️"},
        {"number": "100K+", "label": "Người tham dự", "detail": "Lễ diễu binh", "icon": "👥"},
        {"number": "500+", "label": "Sự kiện", "detail": "Văn hóa nghệ thuật", "icon": "🎭"},
        {"number": "80h", "label": "Chương trình", "detail": "Đặc biệt VOV", "icon": "📻"},
        {"number": "100+", "label": "Quốc gia", "detail": "Hoạt động kỷ niệm", "icon": "🌍"},
        {"number": "10M+", "label": "Lượt xem", "detail": "Trực tuyến", "icon": "📱"}
    ]
    
    stat_cols = 3
    stat_rows = 2
    stat_width = (WIDTH - 2 * margin) // stat_cols
    stat_y_start = stats_y + 320
    
    for idx, stat in enumerate(stats_data):
        row = idx // stat_cols
        col = idx % stat_cols
        x_center = margin + col * stat_width + stat_width // 2
        y_center = stat_y_start + row * 300
        
        box_size = 210
        
        draw.ellipse([x_center - box_size - 5, y_center - box_size - 5, 
                     x_center + box_size + 5, y_center + box_size + 5], 
                    fill='#00000020')
        
        draw.ellipse([x_center - box_size, y_center - box_size, 
                     x_center + box_size, y_center + box_size], 
                    fill='#DA251D', outline='#FFCD00', width=8)
        
        num_bbox = draw.textbbox((0, 0), stat["number"], font=stat_font)
        num_width = num_bbox[2] - num_bbox[0]
        num_height = num_bbox[3] - num_bbox[1]
        draw.text((x_center - num_width // 2, y_center - num_height // 2 - 20), 
                 stat["number"], fill='#FFFFFF', font=stat_font)
        
        label_bbox = draw.textbbox((0, 0), stat["label"], font=label_font)
        label_width = label_bbox[2] - label_bbox[0]
        draw.text((x_center - label_width // 2, y_center + 230), 
                 stat["label"], fill='#DA251D', font=label_font)
        
        detail_bbox = draw.textbbox((0, 0), stat["detail"], font=small_font)
        detail_width = detail_bbox[2] - detail_bbox[0]
        draw.text((x_center - detail_width // 2, y_center + 310), 
                 stat["detail"], fill='#5D6D7E', font=small_font)
    
    footer_y = HEIGHT - 280
    
    footer_gradient = Image.new('RGB', (WIDTH, 280), '#2C3E50')
    footer_draw = ImageDraw.Draw(footer_gradient)
    for i in range(280):
        ratio = i / 280
        r = int(44 + (34 - 44) * ratio)
        g = int(62 + (52 - 62) * ratio)
        b = int(80 + (70 - 80) * ratio)
        footer_draw.line([(0, i), (WIDTH, i)], fill=(r, g, b))
    
    img.paste(footer_gradient, (0, footer_y))
    
    footer_text = "Nguồn: Báo Đảng Cộng Sản Việt Nam | Báo Chính Phủ | Đài Truyền hình Việt Nam"
    bbox = draw.textbbox((0, 0), footer_text, font=body_font)
    footer_width = bbox[2] - bbox[0]
    draw.text(((WIDTH - footer_width) // 2, footer_y + 60), footer_text, 
             fill='#ECF0F1', font=body_font)
    
    copyright_text = "Kỷ niệm 80 năm Quốc khánh 2/9 (1945-2025) | Tạo bởi AI Gemini Imagen-4 với prompt Tiếng Việt"
    bbox = draw.textbbox((0, 0), copyright_text, font=small_font)
    copyright_width = bbox[2] - bbox[0]
    draw.text(((WIDTH - copyright_width) // 2, footer_y + 160), copyright_text, 
             fill='#95A5A6', font=small_font)
    
    print("💾 Bước 3: Lưu file...")
    
    output_png = "/Users/macbook/Library/CloudStorage/OneDrive-Personal/AI_ThucChien/infographic_ultra_premium_final.png"
    img.save(output_png, 'PNG', dpi=(DPI, DPI))
    print(f"✅ Đã lưu PNG: {output_png}")
    
    output_jpg = output_png.replace('.png', '.jpg')
    img.save(output_jpg, 'JPEG', dpi=(DPI, DPI), quality=95)
    print(f"✅ Đã lưu JPG: {output_jpg}")
    
    print()
    print(f"📏 Kích thước: {WIDTH}x{HEIGHT} pixels")
    print(f"🎯 DPI: {DPI}")
    print(f"📐 Kích thước in: 2m x 1m ✅")
    print()
    
    return output_png

if __name__ == "__main__":
    print()
    print("=" * 100)
    print("🇻🇳 CUỘC THI AI THỰC CHIẾN - ĐỀ BÀI SỐ 3 (ULTRA PREMIUM)")
    print("🎯 Infographic với prompt TIẾNG VIỆT và bố cục CHUYÊN NGHIỆP")
    print("=" * 100)
    print()
    
    create_ultra_premium_infographic()
    
    print()
    print("=" * 100)
    print("✨ HOÀN THÀNH INFOGRAPHIC ULTRA PREMIUM!")
    print("🎉 Bố cục 2 cột, shadows, decorative borders, prompt tiếng Việt!")
    print("=" * 100)

