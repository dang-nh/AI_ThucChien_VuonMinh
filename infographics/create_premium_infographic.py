import google.generativeai as genai
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import json
import base64
import requests
import os
from io import BytesIO

API_KEY = "AIzaSyAYl_wQM8yMHUL-jZg2zuiq-XwmyA88Ye0"
genai.configure(api_key=API_KEY)

WIDTH = 7874
HEIGHT = 3937
DPI = 100

def generate_image_with_imagen4(prompt, output_filename, aspect_ratio="16:9"):
    url = "https://generativelanguage.googleapis.com/v1beta/models/imagen-4.0-generate-001:predict"
    headers = {
        "x-goog-api-key": API_KEY,
        "Content-Type": "application/json"
    }
    
    data = {
        "instances": [{"prompt": prompt}],
        "parameters": {
            "sampleCount": 1,
            "aspectRatio": aspect_ratio
        }
    }
    
    try:
        print(f"   🎨 Tạo ảnh: {prompt[:60]}...")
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
        
        print(f"   ⚠️ Không tạo được ảnh: {response.status_code}")
        return None
    except Exception as e:
        print(f"   ❌ Lỗi: {e}")
        return None

def create_placeholder_image(width, height, color, text):
    img = Image.new('RGB', (width, height), color=color)
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 60)
    except:
        font = ImageFont.load_default()
    
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    position = ((width - text_width) // 2, (height - text_height) // 2)
    draw.text(position, text, fill='white', font=font)
    return img

def draw_rounded_rectangle(draw, xy, radius, fill):
    x1, y1, x2, y2 = xy
    draw.rectangle([x1 + radius, y1, x2 - radius, y2], fill=fill)
    draw.rectangle([x1, y1 + radius, x2, y2 - radius], fill=fill)
    draw.pieslice([x1, y1, x1 + radius * 2, y1 + radius * 2], 180, 270, fill=fill)
    draw.pieslice([x2 - radius * 2, y1, x2, y1 + radius * 2], 270, 360, fill=fill)
    draw.pieslice([x1, y2 - radius * 2, x1 + radius * 2, y2], 90, 180, fill=fill)
    draw.pieslice([x2 - radius * 2, y2 - radius * 2, x2, y2], 0, 90, fill=fill)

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

def create_premium_infographic():
    print("=" * 100)
    print("🎨 TẠO INFOGRAPHIC CHUYÊN NGHIỆP VỚI GEMINI IMAGEN-4")
    print("=" * 100)
    print()
    
    img = Image.new('RGB', (WIDTH, HEIGHT), color='#F8F9FA')
    draw = ImageDraw.Draw(img)
    
    try:
        title_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 220)
        subtitle_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 120)
        header_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 100)
        body_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 75)
        small_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 65)
        stat_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 130)
    except:
        print("⚠️ Không tìm thấy font, sử dụng font mặc định")
        title_font = ImageFont.load_default()
        subtitle_font = ImageFont.load_default()
        header_font = ImageFont.load_default()
        body_font = ImageFont.load_default()
        small_font = ImageFont.load_default()
        stat_font = ImageFont.load_default()
    
    print("📸 Bước 1: Tạo hình ảnh với Gemini Imagen-4...")
    print()
    
    images = {}
    image_prompts = {
        "dieu_binh": "Vietnam National Day military parade at Ba Dinh Square, Hanoi, aerial view, thousands of soldiers in formation, Vietnamese flags, grand celebration, photorealistic, professional photography, 16:9",
        "van_hoa": "Traditional Vietnamese cultural performance, ao dai dancers, colorful stage, lanterns, festive atmosphere, national celebration, photorealistic, professional event photography, 16:9",
        "quoc_te": "Vietnamese embassy celebration abroad, people waving Vietnam flags, international friendship, diplomatic event, modern building, photorealistic, 16:9",
        "thien_nguyen": "Vietnamese volunteers helping elderly veterans, emotional moment, gratitude, community service, warm lighting, photorealistic, documentary style, 16:9",
        "broadcast": "Vietnamese news broadcasting studio, professional anchors, modern equipment, national TV station, photorealistic, professional photography, 16:9"
    }
    
    for key, prompt in image_prompts.items():
        img_file = f"/Users/macbook/Library/CloudStorage/OneDrive-Personal/AI_ThucChien/ai_image_{key}.png"
        
        if os.path.exists(img_file):
            print(f"   ♻️  Sử dụng ảnh có sẵn: {key}")
            images[key] = Image.open(img_file)
        else:
            generated_img = generate_image_with_imagen4(prompt, img_file)
            if generated_img:
                images[key] = generated_img
            else:
                print(f"   🎨 Tạo placeholder cho {key}")
                images[key] = create_placeholder_image(1920, 1080, '#DA251D', key.upper())
        print()
    
    print("🎨 Bước 2: Thiết kế layout infographic...")
    print()
    
    for i in range(0, HEIGHT, 300):
        alpha = int(255 * (1 - i / HEIGHT))
        color = (248 + int(7 * i / HEIGHT), 249 + int(6 * i / HEIGHT), 250 + int(5 * i / HEIGHT))
        draw.rectangle([(0, i), (WIDTH, i + 300)], fill=color)
    
    for i in range(0, HEIGHT, 150):
        draw.rectangle([(0, i), (WIDTH, i + 700)], fill=(218, 37, 29, 15))
    
    y_pos = 150
    
    draw.rectangle([(0, y_pos), (WIDTH, y_pos + 650)], fill='#DA251D')
    draw.rectangle([(0, y_pos + 650), (WIDTH, y_pos + 730)], fill='#FFCD00')
    
    star_positions = [(WIDTH // 6 * i, y_pos + 325) for i in range(1, 6)]
    for sx, sy in star_positions:
        points = []
        for i in range(5):
            angle = i * 144 - 90
            import math
            x = sx + math.cos(math.radians(angle)) * 90
            y = sy + math.sin(math.radians(angle)) * 90
            points.append((x, y))
        draw.polygon(points, fill='#FFCD00')
    
    title_text = "KỶ NIỆM 80 NĂM QUỐC KHÁNH"
    bbox = draw.textbbox((0, 0), title_text, font=title_font)
    title_width = bbox[2] - bbox[0]
    draw.text(((WIDTH - title_width) // 2, y_pos + 180), title_text, 
              fill='#FFCD00', font=title_font, stroke_width=4, stroke_fill='#FFFFFF')
    
    subtitle_text = "2/9/1945 - 2/9/2025: 80 Năm Vẻ Vang"
    bbox = draw.textbbox((0, 0), subtitle_text, font=subtitle_font)
    subtitle_width = bbox[2] - bbox[0]
    draw.text(((WIDTH - subtitle_width) // 2, y_pos + 450), subtitle_text, 
              fill='#FFFFFF', font=subtitle_font)
    
    y_pos = 1050
    margin = 180
    
    sections = [
        {
            "title": "LỄ DIỄU BINH TRỌNG ĐẠI TẠI QUẢNG TRƯỜNG BA ĐÌNH",
            "content": "Sáng ngày 2/9/2025, Lễ kỷ niệm và diễu binh diễn ra tại Quảng trường Ba Đình, Hà Nội với sự tham gia của hơn 100.000 người dân, cán bộ, chiến sĩ, học sinh, sinh viên và đại biểu quốc tế. Các lực lượng vũ trang trình diễn khí tài hiện đại, thể hiện sức mạnh quốc phòng và quyết tâm bảo vệ Tổ quốc.",
            "image_key": "dieu_binh",
            "color": "#0066CC"
        },
        {
            "title": "CHƯƠNG TRÌNH '80 NĂM HÀNH TRÌNH VĨ ĐẠI' - VOV",
            "content": "Đài Tiếng nói Việt Nam (VOV) thực hiện chương trình chính luận đặc biệt kéo dài 80 giờ liên tục, tái hiện từng chặng đường lịch sử hào hùng của dân tộc qua lời kể, tư liệu quý và phỏng vấn các nhân chứng lịch sử. Chương trình tạo nên bức tranh toàn cảnh về 80 năm xây dựng và phát triển.",
            "image_key": "broadcast",
            "color": "#00994D"
        },
        {
            "title": "LAN TỎA TINH THẦN QUỐC TẾ - NGƯỜI VIỆT NĂM CHÂU",
            "content": "Các cơ quan đại diện Việt Nam tại hơn 100 quốc gia tổ chức các hoạt động kỷ niệm đa dạng: giao lưu văn hóa, triển lãm ảnh, hội thảo quốc tế, gặp gỡ cộng đồng người Việt Nam ở nước ngoài. Hoạt động góp phần quảng bá hình ảnh đất nước và thắt chặt quan hệ hữu nghị.",
            "image_key": "quoc_te",
            "color": "#FF6600"
        },
        {
            "title": "HOẠT ĐỘNG VĂN HÓA NGHỆ THUẬT TRÊN CẢ NƯỚC",
            "content": "Trên cả nước diễn ra hàng trăm chương trình văn hóa nghệ thuật phong phú: triển lãm ảnh và hiện vật lịch sử, biểu diễn ca nhạc dân tộc, múa hát truyền thống, lễ hội văn hóa. Các di tích lịch sử được tôn tạo, chiếu sáng đặc biệt, tạo không gian kỷ niệm trang trọng.",
            "image_key": "van_hoa",
            "color": "#9933CC"
        },
        {
            "title": "PHONG TRÀO 'UỐNG NƯỚC NHỚ NGUỒN' - TRI ÂN CÔNG ƠN",
            "content": "Hàng nghìn hoạt động tri ân các gia đình liệt sĩ, thương binh, người có công với cách mạng: tặng quà, sửa chữa và xây mới nhà tình nghĩa, khám bệnh và cấp thuốc miễn phí. Phong trào thể hiện truyền thống 'Đền ơn đáp nghĩa' của dân tộc Việt Nam.",
            "image_key": "thien_nguyen",
            "color": "#CC0066"
        }
    ]
    
    for idx, section in enumerate(sections):
        section_height = 680
        
        draw_rounded_rectangle(draw, (margin, y_pos, WIDTH - margin, y_pos + section_height), 
                              30, section["color"])
        
        draw.text((margin + 60, y_pos + 35), section["title"], 
                 fill='#FFFFFF', font=header_font)
        
        if section["image_key"] in images:
            img_obj = images[section["image_key"]]
            img_resized = img_obj.resize((1400, 788), Image.Resampling.LANCZOS)
            
            mask = Image.new('L', img_resized.size, 0)
            mask_draw = ImageDraw.Draw(mask)
            mask_draw.rounded_rectangle([(0, 0), img_resized.size], radius=20, fill=255)
            
            img_pos_x = margin + 80
            img_pos_y = y_pos + 180
            img.paste(img_resized, (img_pos_x, img_pos_y), mask)
            
            text_x = img_pos_x + 1450
            text_width = WIDTH - text_x - margin - 80
            
            lines = wrap_text(section["content"], body_font, text_width, draw)
            text_y = img_pos_y + 50
            for line in lines:
                draw.text((text_x, text_y), line, fill='#FFFFFF', font=body_font)
                text_y += 95
        
        y_pos += section_height + 60
    
    stats_y = y_pos + 80
    stats_height = 900
    
    gradient_img = Image.new('RGB', (WIDTH, stats_height), '#F0F0F5')
    for i in range(stats_height):
        ratio = i / stats_height
        r = int(240 + (230 - 240) * ratio)
        g = int(240 + (235 - 240) * ratio)
        b = int(245 + (240 - 245) * ratio)
        draw_temp = ImageDraw.Draw(gradient_img)
        draw_temp.line([(0, i), (WIDTH, i)], fill=(r, g, b))
    
    img.paste(gradient_img, (0, stats_y))
    
    stats_title = "📊 THỐNG KÊ NỔI BẬT"
    bbox = draw.textbbox((0, 0), stats_title, font=subtitle_font)
    stats_title_width = bbox[2] - bbox[0]
    draw.text(((WIDTH - stats_title_width) // 2, stats_y + 80), stats_title, 
             fill='#DA251D', font=subtitle_font)
    
    stats_data = [
        {"number": "63/63", "label": "Tỉnh thành", "detail": "Tổ chức kỷ niệm"},
        {"number": "100K+", "label": "Người tham dự", "detail": "Lễ diễu binh"},
        {"number": "500+", "label": "Sự kiện", "detail": "Văn hóa nghệ thuật"},
        {"number": "80h", "label": "Chương trình", "detail": "Đặc biệt VOV"},
        {"number": "100+", "label": "Quốc gia", "detail": "Hoạt động kỷ niệm"},
        {"number": "10M+", "label": "Lượt xem", "detail": "Trực tuyến"}
    ]
    
    cols = 3
    rows = 2
    stat_width = (WIDTH - 2 * margin) // cols
    stat_y_start = stats_y + 320
    
    for idx, stat in enumerate(stats_data):
        row = idx // cols
        col = idx % cols
        x_center = margin + col * stat_width + stat_width // 2
        y_center = stat_y_start + row * 280
        
        box_size = 200
        draw.ellipse([x_center - box_size, y_center - box_size, 
                     x_center + box_size, y_center + box_size], 
                    fill='#DA251D', outline='#FFFFFF', width=12)
        
        num_bbox = draw.textbbox((0, 0), stat["number"], font=stat_font)
        num_width = num_bbox[2] - num_bbox[0]
        num_height = num_bbox[3] - num_bbox[1]
        draw.text((x_center - num_width // 2, y_center - num_height // 2 - 15), 
                 stat["number"], fill='#FFFFFF', font=stat_font)
        
        label_bbox = draw.textbbox((0, 0), stat["label"], font=body_font)
        label_width = label_bbox[2] - label_bbox[0]
        draw.text((x_center - label_width // 2, y_center + 220), 
                 stat["label"], fill='#DA251D', font=body_font)
        
        detail_bbox = draw.textbbox((0, 0), stat["detail"], font=small_font)
        detail_width = detail_bbox[2] - detail_bbox[0]
        draw.text((x_center - detail_width // 2, y_center + 305), 
                 stat["detail"], fill='#666666', font=small_font)
    
    footer_y = HEIGHT - 250
    draw.rectangle([(0, footer_y - 30), (WIDTH, HEIGHT)], fill='#2C3E50')
    
    footer_text = "Nguồn: Báo Đảng Cộng Sản Việt Nam | Báo Chính Phủ | Đài Truyền hình Việt Nam"
    bbox = draw.textbbox((0, 0), footer_text, font=body_font)
    footer_width = bbox[2] - bbox[0]
    draw.text(((WIDTH - footer_width) // 2, footer_y + 40), footer_text, 
             fill='#ECF0F1', font=body_font)
    
    copyright_text = "Kỷ niệm 80 năm Quốc khánh 2/9 (1945-2025) | Tạo bởi AI Imagen-4"
    bbox = draw.textbbox((0, 0), copyright_text, font=small_font)
    copyright_width = bbox[2] - bbox[0]
    draw.text(((WIDTH - copyright_width) // 2, footer_y + 140), copyright_text, 
             fill='#95A5A6', font=small_font)
    
    print("💾 Bước 3: Lưu file infographic...")
    
    output_png = "/Users/macbook/Library/CloudStorage/OneDrive-Personal/AI_ThucChien/infographic_premium_80nam_final.png"
    img.save(output_png, 'PNG', dpi=(DPI, DPI))
    print(f"✅ Đã lưu PNG: {output_png}")
    
    output_jpg = output_png.replace('.png', '.jpg')
    img.save(output_jpg, 'JPEG', dpi=(DPI, DPI), quality=95)
    print(f"✅ Đã lưu JPG: {output_jpg}")
    
    print()
    print(f"📏 Kích thước: {WIDTH}x{HEIGHT} pixels")
    print(f"🎯 DPI: {DPI}")
    print(f"📐 Kích thước in: 2m x 1m")
    print()
    
    return output_png

if __name__ == "__main__":
    print()
    print("=" * 100)
    print("🇻🇳 CUỘC THI AI THỰC CHIẾN - ĐỀ BÀI SỐ 3 (PHIÊN BẢN PREMIUM)")
    print("🎯 Tạo infographic với Gemini Imagen-4 và thiết kế chuyên nghiệp")
    print("=" * 100)
    print()
    
    create_premium_infographic()
    
    print()
    print("=" * 100)
    print("✨ HOÀN THÀNH INFOGRAPHIC CHUYÊN NGHIỆP!")
    print("🎉 Infographic với hình ảnh AI chất lượng cao đã sẵn sàng!")
    print("=" * 100)

