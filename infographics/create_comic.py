import os
import json
import base64
import requests
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
import time
import google.generativeai as genai

class ComicGenerator:
    def __init__(self, api_key, api_base="https://generativelanguage.googleapis.com/v1beta"):
        self.api_key = api_key
        self.api_base = api_base
        self.headers = {
            "Content-Type": "application/json",
            "x-goog-api-key": api_key
        }
        genai.configure(api_key=api_key)
        self.a4_size = (2480, 3508)
        self.dpi = 300
        
    def generate_image(self, prompt, size="1024x1024", model="imagen-4.0-generate-001"):
        print(f"Generating image with prompt: {prompt[:100]}...")
        # Map size (e.g. 1024x1024) -> aspectRatio expected by Imagen predict
        aspect_ratio = "1:1"
        try:
            if isinstance(size, str) and "x" in size:
                w_str, h_str = size.split("x")
                w = max(int(w_str), 1)
                h = max(int(h_str), 1)
                # Reduce to small integers to form ratio
                from math import gcd
                g = gcd(w, h)
                rw, rh = w // g, h // g
                aspect_ratio = f"{rw}:{rh}"
        except Exception:
            aspect_ratio = "1:1"

        url = f"{self.api_base}/models/{model}:predict"
        data = {
            "instances": [
                {"prompt": prompt}
            ],
            "parameters": {
                "sampleCount": 1,
                "aspectRatio": aspect_ratio
            }
        }
        try:
            response = requests.post(url, headers=self.headers, json=data)
            response.raise_for_status()
            result = response.json()
            preds = result.get("predictions")
            if not preds or not isinstance(preds, list):
                raise ValueError("No predictions in response")
            b64 = preds[0].get("bytesBase64Encoded")
            if not b64:
                raise ValueError("bytesBase64Encoded missing in prediction")
            image_bytes = base64.b64decode(b64)
            img = Image.open(BytesIO(image_bytes))
            return img
        except Exception as e:
            print(f"Error generating image: {e}")
            if hasattr(e, 'response') and e.response is not None:
                try:
                    print(f"Response: {e.response.text}")
                except Exception:
                    pass
            return None
    
    def create_text_overlay(self, image, text, position="bottom", font_size=40):
        draw = ImageDraw.Draw(image)
        
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Unicode.ttf", font_size)
        except:
            font = ImageFont.load_default()
        
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        if position == "bottom":
            x = (image.width - text_width) // 2
            y = image.height - text_height - 50
        elif position == "top":
            x = (image.width - text_width) // 2
            y = 50
        else:
            x, y = position
        
        padding = 20
        draw.rectangle(
            [x - padding, y - padding, x + text_width + padding, y + text_height + padding],
            fill=(0, 0, 0, 180)
        )
        
        draw.text((x, y), text, fill="white", font=font)
        
        return image
    
    def create_page_layout(self, images, texts, layout_type="single"):
        page = Image.new('RGB', self.a4_size, 'white')
        
        if layout_type == "single":
            if len(images) > 0:
                img = images[0].resize(self.a4_size, Image.Resampling.LANCZOS)
                page.paste(img, (0, 0))
                if len(texts) > 0:
                    page = self.create_text_overlay(page, texts[0])
        
        elif layout_type == "1_large_2_small":
            if len(images) >= 1:
                img1 = images[0].resize((self.a4_size[0], int(self.a4_size[1] * 0.6)), Image.Resampling.LANCZOS)
                page.paste(img1, (0, 0))
                if len(texts) > 0:
                    page = self.create_text_overlay(img1, texts[0], position=(50, int(self.a4_size[1] * 0.5)))
            
            if len(images) >= 2:
                img2 = images[1].resize((self.a4_size[0] // 2, int(self.a4_size[1] * 0.4)), Image.Resampling.LANCZOS)
                page.paste(img2, (0, int(self.a4_size[1] * 0.6)))
                if len(texts) > 1:
                    page = self.create_text_overlay(img2, texts[1], position=(50, int(self.a4_size[1] * 0.9)))
            
            if len(images) >= 3:
                img3 = images[2].resize((self.a4_size[0] // 2, int(self.a4_size[1] * 0.4)), Image.Resampling.LANCZOS)
                page.paste(img3, (self.a4_size[0] // 2, int(self.a4_size[1] * 0.6)))
                if len(texts) > 2:
                    page = self.create_text_overlay(img3, texts[2], position=(self.a4_size[0] // 2 + 50, int(self.a4_size[1] * 0.9)))
        
        elif layout_type == "2x2":
            positions = [
                (0, 0),
                (self.a4_size[0] // 2, 0),
                (0, self.a4_size[1] // 2),
                (self.a4_size[0] // 2, self.a4_size[1] // 2)
            ]
            
            for i, (img, text) in enumerate(zip(images[:4], texts[:4])):
                resized_img = img.resize((self.a4_size[0] // 2, self.a4_size[1] // 2), Image.Resampling.LANCZOS)
                resized_img = self.create_text_overlay(resized_img, text, font_size=30)
                page.paste(resized_img, positions[i])
        
        elif layout_type == "1_large_1_small":
            if len(images) >= 1:
                img1 = images[0].resize((self.a4_size[0], int(self.a4_size[1] * 0.7)), Image.Resampling.LANCZOS)
                page.paste(img1, (0, 0))
                if len(texts) > 0:
                    page = self.create_text_overlay(img1, texts[0])
            
            if len(images) >= 2:
                img2 = images[1].resize((self.a4_size[0], int(self.a4_size[1] * 0.3)), Image.Resampling.LANCZOS)
                page.paste(img2, (0, int(self.a4_size[1] * 0.7)))
                if len(texts) > 1:
                    page = self.create_text_overlay(img2, texts[1])
        
        elif layout_type == "3_panels":
            panel_height = self.a4_size[1] // 3
            
            for i, (img, text) in enumerate(zip(images[:3], texts[:3])):
                resized_img = img.resize((self.a4_size[0], panel_height), Image.Resampling.LANCZOS)
                resized_img = self.create_text_overlay(resized_img, text)
                page.paste(resized_img, (0, i * panel_height))
        
        return page
    
    def save_pages_as_pdf(self, pages, output_file="comic_output.pdf"):
        if len(pages) == 0:
            print("No pages to save!")
            return
        
        pages[0].save(
            output_file,
            "PDF",
            resolution=self.dpi,
            save_all=True,
            append_images=pages[1:] if len(pages) > 1 else []
        )
        print(f"Comic saved as {output_file}")


def main():
    API_KEY = os.getenv("THUCCHIEN_API_KEY", "AIzaSyAYl_wQM8yMHUL-jZg2zuiq-XwmyA88Ye0")
    
    if API_KEY == "your-api-key-here":
        print("Please set THUCCHIEN_API_KEY environment variable or update the script with your API key")
        return
    
    print(f"Using API Key: {API_KEY[:20]}...")
    
    generator = ComicGenerator(API_KEY)
    pages = []
    
    script = [
        {
            "page": 0,
            "title": "Trang Bìa",
            "layout": "single",
            "prompts": [
                "Vietnamese national celebration at Ba Dinh Square, red flags with yellow stars flying everywhere, grand Ho Chi Minh monument in center, golden sunlight, patriotic atmosphere, wide angle view, epic composition, photorealistic, 4k quality"
            ],
            "texts": ["80 NĂM QUỐC KHÁNH\n2/9/1945 - 2/9/2025\nHành Trình Vẻ Vang - Khát Vọng Tương Lai"]
        },
        {
            "page": 1,
            "title": "Trang 1 - Buổi Sáng Lịch Sử",
            "layout": "1_large_2_small",
            "prompts": [
                "Vietnamese military parade at Ba Dinh Square, soldiers in perfect formation, red flags with yellow stars, grand ceremony, morning golden light, patriotic atmosphere, wide angle, professional photography, photorealistic",
                "Vietnamese government leaders at podium during ceremony, formal event, Vietnamese flag backdrop, solemn dignified atmosphere, official state event, professional photography",
                "Vietnamese people waving red flags celebrating, joyful happy faces, crowd of thousands, patriotic celebration, national pride, emotional moment, vibrant colors"
            ],
            "texts": [
                "Sáng 2/9/2025, lễ diễu binh long trọng tại Quảng trường Ba Đình",
                "Lãnh đạo Đảng và Nhà nước dự lễ",
                "Niềm vui tự hào của người dân cả nước"
            ]
        },
        {
            "page": 2,
            "title": "Trang 2 - Khối Diễu Hành",
            "layout": "2x2",
            "prompts": [
                "Vietnamese journalists and reporters marching in parade, holding professional cameras and banners, press members wearing press badges, celebration parade, professional photography",
                "Vietnamese youth and students in parade, energetic young people, holding colorful banners, dancing and celebrating, youthful energy, vibrant atmosphere",
                "Vietnamese doctors and medical staff in white coats marching, holding medical symbols, healthcare workers in parade, proud march, professional attire",
                "Vietnamese workers and farmers in parade, traditional conical hats, work tools, labor class representing, patriotic march, authentic Vietnamese scene"
            ],
            "texts": [
                "Khối Báo chí Cách mạng Việt Nam",
                "Thế hệ trẻ - tương lai đất nước",
                "Đội ngũ y tế - chiến sĩ áo trắng",
                "Công nhân, nông dân - nền tảng đất nước"
            ]
        },
        {
            "page": 3,
            "title": "Trang 3 - Khởi Công Công Trình",
            "layout": "1_large_1_small",
            "prompts": [
                "Vietnamese highway construction groundbreaking ceremony, government leaders pressing ceremonial start button, modern construction equipment, workers in safety gear, infrastructure project, professional event photography",
                "Illustrated map of Vietnam with 250 marked construction project locations across country, infrastructure development indicators, national projects, clean modern design, informative visualization"
            ],
            "texts": [
                "Khởi công cao tốc Hòa Liên - Túy Loan\n1 trong 250 công trình chào mừng",
                "250 công trình khởi công và khánh thành khắp cả nước"
            ]
        },
        {
            "page": 4,
            "title": "Trang 4 - Chương Trình 80 Giờ",
            "layout": "3_panels",
            "prompts": [
                "Vietnamese radio studio VOV, professional broadcasters at work, large display showing '80 hours continuous broadcast', special program setup, modern broadcasting equipment, professional lighting",
                "Vietnamese war veteran with medals sharing stories, elderly person with emotional expression, historical witness, documentary style, respectful atmosphere, natural lighting",
                "Vietnamese multi-generation family listening to radio together in living room, grandparents parents and children, emotional listening moment, warm family atmosphere, cozy interior"
            ],
            "texts": [
                "VOV - '80 năm hành trình vĩ đại' dài 80 giờ liên tục",
                "Những nhân chứng lịch sử chia sẻ hành trình 80 năm",
                "Cả nước cùng lắng nghe hành trình vẻ vang"
            ]
        },
        {
            "page": 5,
            "title": "Trang 5 - Văn Hóa Nghệ Thuật",
            "layout": "2x2",
            "prompts": [
                "Vietnamese traditional dance performance, elegant dancers in beautiful ao dai costumes, fan dance and dragon dance, cultural performance on stage, graceful movements, vibrant traditional colors",
                "Vietnamese modern music concert, young talented singers performing, spectacular stage lights and effects, contemporary patriotic music, energetic vibrant performance, enthusiastic audience",
                "Vietnamese photo exhibition showing 80 years of history, people viewing historical photographs on walls, museum gallery setting, documentary photography display, educational cultural event",
                "Spectacular Vietnamese fireworks display in night sky, colorful fireworks bursting, multiple colors red gold green, grand celebration, magnificent pyrotechnics, festive atmosphere"
            ],
            "texts": [
                "Hồn Việt qua vũ điệu truyền thống",
                "Giai điệu yêu nước của thế hệ trẻ",
                "Triển lãm '80 năm qua ảnh'",
                "Đêm pháo hoa rực rỡ khắp cả nước"
            ]
        },
        {
            "page": 6,
            "title": "Trang 6 - Người Việt Năm Châu",
            "layout": "3_panels",
            "prompts": [
                "Vietnamese diaspora community celebrating abroad, people wearing traditional ao dai, waving Vietnamese flags with red and yellow stars, overseas Vietnamese gathering, patriotic celebration, diverse international setting",
                "Vietnamese children abroad in classroom learning about Vietnam, Vietnamese flag on wall, Vietnam map, cultural education, young generation connecting with roots, educational setting",
                "Vietnamese traditional food beautifully displayed on festive table, pho bowls, banh mi, spring rolls, cultural cuisine, elegant presentation, authentic Vietnamese dishes, celebration feast"
            ],
            "texts": [
                "Người Việt khắp năm châu hướng về Tổ quốc",
                "Thế hệ trẻ không quên nguồn cội",
                "Hương vị Việt Nam mãi trong tim"
            ]
        },
        {
            "page": 7,
            "title": "Trang 7 - Tinh Thần Đoàn Kết",
            "layout": "1_large_1_small",
            "prompts": [
                "Vietnamese people across the nation singing national anthem together, diverse crowd with hands on hearts, solemn respectful expression, nationwide unity moment, emotional patriotic scene, from north to south Vietnam, powerful composition",
                "Close-up of diverse Vietnamese hands joining together, workers farmers intellectuals soldiers hands clasped, unity symbol, solidarity, national cohesion, powerful meaningful gesture, inspiring image"
            ],
            "texts": [
                "Một trái tim - Một tiếng nói - Một Tổ quốc Việt Nam",
                "Đoàn kết - Sức mạnh của dân tộc"
            ]
        },
        {
            "page": 8,
            "title": "Trang 8 - Trang Kết",
            "layout": "single",
            "prompts": [
                "Inspiring Vietnamese sunrise landscape, large red flag with yellow star flying proudly in foreground, background showing modern highways, developed cities with skyscrapers, lush green rice fields, Vietnamese children holding books smiling looking toward bright future, hopeful optimistic vision, beautiful golden hour lighting, cinematic composition, photorealistic, 4k quality"
            ],
            "texts": [
                "80 năm qua - Hành trình vẻ vang\nTương lai - Khát vọng phát triển\nViệt Nam đoàn kết, phát triển, hội nhập và vươn lên"
            ]
        }
    ]
    
    print("Starting comic generation...")
    print(f"Total pages to generate: {len(script)}")
    
    for page_data in script:
        print(f"\n{'='*60}")
        print(f"Creating Page {page_data['page']}: {page_data['title']}")
        print(f"{'='*60}")
        
        images = []
        for i, prompt in enumerate(page_data['prompts']):
            print(f"\nGenerating image {i+1}/{len(page_data['prompts'])} for page {page_data['page']}...")
            img = generator.generate_image(prompt, size="1024x1024")
            
            if img:
                images.append(img)
                time.sleep(2)
            else:
                print(f"Failed to generate image {i+1}, using placeholder")
                placeholder = Image.new('RGB', (1024, 1024), color='lightgray')
                images.append(placeholder)
        
        print(f"\nCreating page layout: {page_data['layout']}")
        page = generator.create_page_layout(images, page_data['texts'], page_data['layout'])
        pages.append(page)
        
        page.save(f"page_{page_data['page']:02d}_{page_data['title'].replace(' ', '_')}.png")
        print(f"Page {page_data['page']} saved as PNG")
    
    print(f"\n{'='*60}")
    print("Saving all pages as PDF...")
    print(f"{'='*60}")
    generator.save_pages_as_pdf(pages, "Ky_Niem_80_Nam_Quoc_Khanh_2025.pdf")
    
    print("\n" + "="*60)
    print("COMIC GENERATION COMPLETED!")
    print("="*60)
    print(f"Total pages created: {len(pages)}")
    print(f"Output file: Ky_Niem_80_Nam_Quoc_Khanh_2025.pdf")
    print("Individual page images also saved as PNG files")


if __name__ == "__main__":
    main()

