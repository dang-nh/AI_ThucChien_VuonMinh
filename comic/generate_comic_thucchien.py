import os
import yaml
import base64
import requests
from pathlib import Path
from io import BytesIO
from PIL import Image
import time
from openai import OpenAI
import re # <<< THÊM MỚI

class ThucChienComicGenerator:
    def __init__(self, api_key):
        self.api_key = api_key
        self.client = OpenAI(
            api_key=api_key,
            base_url="https://api.thucchien.ai"
        )
    
    def encode_image_to_base64(self, image):
        buffered = BytesIO()
        image.save(buffered, format="PNG")
        return base64.b64encode(buffered.getvalue()).decode('utf-8')
    
    # <<< THAY ĐỔI 1: Cải thiện logic generate, truyền ảnh tham chiếu trực tiếp hơn
    def generate_image(self, prompt, reference_image=None, retry=3):
        for attempt in range(retry):
            try:
                # Ưu tiên nano-banana nếu có ảnh tham chiếu
                if reference_image:
                    print(f"  Đang thử nano-banana (multimodal) với ảnh tham chiếu...")
                    img = self._generate_with_nano_banana(prompt, reference_image)
                    if img:
                        return img
                
                # Fallback hoặc trường hợp không có ảnh tham chiếu: dùng imagen-4
                print(f"  Đang thử imagen-4 (text-to-image)...")
                img = self._generate_with_imagen4(prompt)
                if img:
                    return img
                
            except Exception as e:
                print(f"  Lần thử {attempt+1}/{retry} thất bại: {e}")
                if attempt < retry - 1:
                    time.sleep(2 ** attempt)
                else:
                    return None
        return None
    
    # <<< THAY ĐỔI 2: Cải thiện cách gửi prompt và ảnh cho nano-banana
    def _generate_with_nano_banana(self, prompt, reference_image):
        try:
            # Gửi ảnh và prompt trong cùng một message để model hiểu rõ hơn
            messages = [{
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": "Đây là ảnh tham chiếu thiết kế nhân vật chuẩn. Hãy tuân thủ nghiêm ngặt thiết kế này."
                    },
                    {
                        "type": "image_url",
                        "image_url": { "url": f"data:image/png;base64,{self.encode_image_to_base64(reference_image)}" }
                    }
                ]
            },
            {
                "role": "assistant",
                "content": "Tôi đã hiểu. Tôi sẽ bám sát thiết kế nhân vật từ ảnh tham chiếu."
            },
            {
                "role": "user",
                "content": prompt
            }]
            
            response = self.client.chat.completions.create(
                model="nano-banana",
                messages=messages,
                max_tokens=16000,
                temperature=0.7
            )
            
            content = response.choices[0].message.content
            
            if hasattr(response.choices[0].message, 'image_url'):
                image_url = response.choices[0].message.image_url
                if image_url and image_url.startswith('data:image'):
                    b64_data = image_url.split(',')[1]
                    return Image.open(BytesIO(base64.b64decode(b64_data)))
            
            if '![' in content and '](' in content:
                match = re.search(r'!\[.*?\]\((data:image/[^)]+)\)', content)
                if match:
                    data_url = match.group(1)
                    b64_data = data_url.split(',')[1]
                    return Image.open(BytesIO(base64.b64decode(b64_data)))
            
            return None
            
        except Exception as e:
            print(f"    Nano-banana thất bại: {e}")
            return None
    
    def _generate_with_imagen4(self, prompt):
        try:
            response = self.client.images.generate(
                model="imagen-4",
                prompt=prompt,
                n=1,
                size="1024x1536"  # A4 vertical ratio
            )
            
            if response.data and len(response.data) > 0:
                image_data = response.data[0]
                if hasattr(image_data, 'b64_json') and image_data.b64_json:
                    return Image.open(BytesIO(base64.b64decode(image_data.b64_json)))
                elif hasattr(image_data, 'url') and image_data.url:
                    if image_data.url.startswith('data:image'):
                        b64_data = image_data.url.split(',')[1]
                        return Image.open(BytesIO(base64.b64decode(b64_data)))
                    else:
                        img_response = requests.get(image_data.url)
                        return Image.open(BytesIO(img_response.content))
            return None
        except Exception as e:
            print(f"    Imagen-4 thất bại: {e}")
            return None
    
    # <<< THAY ĐỔI 3: Hàm build prompt "thông minh" hơn, sử dụng các biến trong config
    def build_panel_prompt(self, panel_config, master_style, character_tokens):
        # Lấy các trường từ config của panel
        prompt_components = [
            panel_config.get("scene_focus", ""),
            f"Bối cảnh: {panel_config.get('setting', '')}",
            f"Hành động/Tâm trạng: {panel_config.get('action_mood', '')}",
            f"Góc máy: {panel_config.get('camera', 'medium shot, eye-level')}",
            f"Ánh sáng: {panel_config.get('lighting', 'warm natural light')}",
            panel_config.get("characters", ""),
            panel_config.get("consistency_notes", "") # Thêm ghi chú nhất quán
        ]

        # Ghép các phần thành một prompt thô
        full_prompt = ", ".join(filter(None, prompt_components))
        
        # Thay thế các token nhân vật (ví dụ: An_H80N) bằng mô tả chi tiết
        for token, description in character_tokens.items():
            full_prompt = full_prompt.replace(token, description)
            
        # Nối style chủ đạo vào cuối
        final_prompt = f"{full_prompt}. PHONG CÁCH: {master_style}"
        
        return final_prompt

def load_config(config_path):
    with open(config_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def generate_comic_from_config(config_path, output_dir="output"):
    config = load_config(config_path)
    
    # <<< THAY ĐỔI 4: Lấy API key từ biến môi trường
    api_key = "sk-P-_CCMOZXapmlTxBSZVW5g"
    if not api_key:
        raise ValueError("Biến môi trường THUCCHIEN_API_KEY chưa được thiết lập. Hãy set key của bạn.")
    
    generator = ThucChienComicGenerator(api_key)
    
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    panels_dir = output_path / "panels"
    panels_dir.mkdir(exist_ok=True)
    pages_dir = output_path / "pages"
    pages_dir.mkdir(exist_ok=True)
    
    print(f"\n{'='*60}")
    print(f"AI THỰC CHIẾN COMIC GENERATOR")
    print(f"Đang tạo truyện: {config.get('title', 'Không có tiêu đề')}")
    print(f"{'='*60}\n")
    
    # Lấy các thiết lập chung từ config
    master_style = config.get("master_style", "clean cel-shading comic style, A4 vertical")
    character_tokens = config.get("character_tokens", {})
    
    pages = config.get("pages", [])
    character_sheet_image = None # <<< THAY ĐỔI 5: Biến lưu trữ ảnh tham chiếu chuẩn duy nhất

    for page_data in pages:
        page_num = page_data.get("page", 0)
        title = page_data.get("title", f"Page_{page_num}")
        panels = page_data.get("panels", [])
        is_character_sheet = page_data.get("is_character_sheet", False)
        
        print(f"[Trang {page_num}] {title}")
        print("-" * 60)
        
        panel_images = []
        
        for idx, panel_config in enumerate(panels):
            panel_id = f"p{page_num}_panel{idx+1}"
            print(f"  Đang tạo panel {idx+1}/{len(panels)}...")
            
            # Xây dựng prompt thông minh
            prompt = generator.build_panel_prompt(panel_config, master_style, character_tokens)
            
            # <<< THAY ĐỔI 6: Sử dụng ảnh tham chiếu chuẩn
            # Nếu là character sheet, không cần ảnh tham chiếu.
            # Nếu không phải, dùng ảnh character sheet đã tạo trước đó.
            ref_image_to_use = None
            if not is_character_sheet:
                ref_image_to_use = character_sheet_image

            img = generator.generate_image(prompt, ref_image_to_use)
            
            if img:
                panel_path = panels_dir / f"{panel_id}.png"
                img.save(panel_path)
                panel_images.append(img)
                print(f"    ✓ Đã lưu: {panel_path}")
                
                # Nếu đây là trang character sheet, lưu ảnh này làm tham chiếu chuẩn
                if is_character_sheet:
                    character_sheet_image = img
                    print(f"    → Đã lưu ảnh này làm ảnh tham chiếu nhân vật chuẩn.")
            else:
                print(f"    ✗ Tạo panel {idx+1} thất bại")
            
            time.sleep(1)
        
        # Logic ghép trang giữ nguyên vì nó đã tốt
        if panel_images and not is_character_sheet:
            page_img = Image.new("RGB", (1024, 1536), color="white")
            if len(panel_images) == 1:
                page_img = panel_images[0].resize((1024, 1536), Image.Resampling.LANCZOS)
            elif len(panel_images) == 2:
                top = panel_images[0].resize((1024, 768), Image.Resampling.LANCZOS)
                bottom = panel_images[1].resize((1024, 768), Image.Resampling.LANCZOS)
                page_img.paste(top, (0, 0))
                page_img.paste(bottom, (0, 768))
            elif len(panel_images) >= 3:
                h = 1536 // len(panel_images)
                for i, p_img in enumerate(panel_images):
                    resized = p_img.resize((1024, h), Image.Resampling.LANCZOS)
                    page_img.paste(resized, (0, i * h))
            
            safe_title = re.sub(r'[\\/*?:"<>|]', "", title) # Làm sạch tên file
            page_path = pages_dir / f"page_{page_num:02d}_{safe_title.replace(' ', '_')}.png"
            page_img.save(page_path, dpi=(300, 300))
            print(f"  ✓ Trang đã được ghép và lưu: {page_path}")
        
        print()
    
    print(f"{'='*60}")
    print(f"HOÀN TẤT! Truyện đã được lưu tại thư mục: {output_path}")
    if character_sheet_image:
        print("Đã sử dụng ảnh tham chiếu nhân vật chuẩn để đảm bảo tính nhất quán.")
    print(f"{'='*60}\n")

if __name__ == "__main__":
    import sys
    config_file = sys.argv[1] if len(sys.argv) > 1 else "comic_config_advanced.yaml"
    output_directory = sys.argv[2] if len(sys.argv) > 2 else "output"
    generate_comic_from_config(config_file, output_directory)