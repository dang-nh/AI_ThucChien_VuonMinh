import os
import yaml
import base64
import requests
from pathlib import Path
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont
import time
from openai import OpenAI
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader


class ThucChienComicPDFGenerator:
    def __init__(self, api_key):
        self.api_key = api_key
        self.client = OpenAI(
            api_key=api_key,
            base_url="https://api.thucchien.ai"
        )
        self.character_references = {}
        self.a4_size = (210*mm, 297*mm)
    
    def encode_image_to_base64(self, image):
        buffered = BytesIO()
        image.save(buffered, format="PNG")
        return base64.b64encode(buffered.getvalue()).decode('utf-8')
    
    def generate_image_with_context(self, prompt, reference_images=None, retry=3):
        messages = []
        
        if reference_images:
            for ref_id, ref_img in reference_images.items():
                messages.append({
                    "role": "user",
                    "content": [
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/png;base64,{self.encode_image_to_base64(ref_img)}"
                            }
                        }
                    ]
                })
                messages.append({
                    "role": "assistant",
                    "content": f"I've seen the reference image."
                })
        
        messages.append({
            "role": "user",
            "content": prompt
        })
        
        for attempt in range(retry):
            try:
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
                        image_bytes = base64.b64decode(b64_data)
                        return Image.open(BytesIO(image_bytes))
                
                if '![' in content and '](' in content:
                    import re
                    match = re.search(r'!\[.*?\]\((data:image/[^)]+)\)', content)
                    if match:
                        data_url = match.group(1)
                        b64_data = data_url.split(',')[1]
                        image_bytes = base64.b64decode(b64_data)
                        return Image.open(BytesIO(image_bytes))
                
                print(f"  No image found. Trying alternative API...")
                
                img_response = self.client.images.generate(
                    model="imagen-4",
                    prompt=prompt,
                    size="1024x1536",
                    n=1
                )
                
                if hasattr(img_response, 'data') and len(img_response.data) > 0:
                    image_url = img_response.data[0].url
                    if image_url.startswith('data:image'):
                        b64_data = image_url.split(',')[1]
                        image_bytes = base64.b64decode(b64_data)
                        return Image.open(BytesIO(image_bytes))
                    else:
                        img_data = requests.get(image_url).content
                        return Image.open(BytesIO(img_data))
                
                return None
            
            except Exception as e:
                print(f"  Attempt {attempt+1}/{retry} failed: {e}")
                if attempt < retry - 1:
                    time.sleep(2 ** attempt)
                else:
                    return None
        
        return None
    
    def build_panel_prompt(self, panel_config, is_first_panel=False):
        scene_focus = panel_config.get("scene_focus", "")
        setting = panel_config.get("setting", "")
        action_mood = panel_config.get("action_mood", "")
        camera = panel_config.get("camera", "medium shot, eye-level")
        lighting = panel_config.get("lighting", "warm natural light")
        characters = panel_config.get("characters", "")
        style = panel_config.get("style", "clean cel-shading comic style, A4 vertical")
        
        if is_first_panel:
            prompt_parts = [
                f"Create a comic panel: {scene_focus}",
                f"Characters: {characters}" if characters else "",
                f"Setting: {setting}" if setting else "",
                f"Action/Mood: {action_mood}" if action_mood else "",
                f"Camera: {camera}",
                f"Lighting: {lighting}",
                f"Style: {style}"
            ]
        else:
            prompt_parts = [
                f"Create next panel with same characters: {scene_focus}",
                f"Setting: {setting}" if setting else "",
                f"Action/Mood: {action_mood}" if action_mood else "",
                f"Camera: {camera}",
                f"Lighting: {lighting}",
                f"Style: {style}"
            ]
        
        return "\n".join([p for p in prompt_parts if p])
    
    def create_pdf_page(self, pdf_canvas, page_img, page_num, total_pages):
        if page_img:
            img_width, img_height = page_img.size
            pdf_canvas.drawImage(
                ImageReader(page_img),
                0, 0,
                width=self.a4_size[0],
                height=self.a4_size[1],
                preserveAspectRatio=True
            )
        
        pdf_canvas.showPage()


def load_config(config_path):
    with open(config_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def generate_comic_pdf(config_path, output_pdf="comic_output.pdf", output_dir="output_advanced"):
    config = load_config(config_path)
    
    api_key = os.getenv("THUCCHIEN_API_KEY")
    if not api_key:
        raise ValueError("THUCCHIEN_API_KEY environment variable not set")
    
    generator = ThucChienComicPDFGenerator(api_key)
    
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    
    panels_dir = output_path / "panels"
    panels_dir.mkdir(exist_ok=True)
    
    pages_dir = output_path / "pages"
    pages_dir.mkdir(exist_ok=True)
    
    print(f"\n{'='*70}")
    print(f"COMIC PDF GENERATOR - {config.get('title', 'Comic')}")
    print(f"{'='*70}\n")
    
    pages = config.get("pages", [])
    page_images = []
    
    for page_data in pages:
        page_num = page_data.get("page", 1)
        title = page_data.get("title", f"Page {page_num}")
        panels = page_data.get("panels", [])
        is_character_sheet = page_data.get("is_character_sheet", False)
        is_cover = page_data.get("is_cover", False)
        is_credits = page_data.get("is_credits", False)
        
        print(f"[Page {page_num}] {title}")
        print("-" * 70)
        
        if is_credits:
            credits_img = Image.new("RGB", (1024, 1536), color="white")
            draw = ImageDraw.Draw(credits_img)
            
            try:
                font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 40)
            except:
                font = ImageFont.load_default()
            
            credits_text = page_data.get("content", "")
            draw.text((512, 768), credits_text, fill="black", font=font, anchor="mm")
            
            page_path = pages_dir / f"page_{page_num:02d}_Credits.png"
            credits_img.save(page_path)
            page_images.append(credits_img)
            print(f"  ✓ Credits page created")
            continue
        
        panel_imgs = []
        
        for idx, panel_config in enumerate(panels):
            panel_id = f"p{page_num}_panel{idx+1}"
            print(f"  Generating panel {idx+1}/{len(panels)}...")
            
            is_first = (page_num == 0) or (is_cover and idx == 0)
            
            prompt = generator.build_panel_prompt(panel_config, is_first_panel=is_first)
            
            reference_imgs = None
            if not is_first and generator.character_references:
                reference_imgs = generator.character_references
            
            img = generator.generate_image_with_context(prompt, reference_imgs)
            
            if img:
                panel_path = panels_dir / f"{panel_id}.png"
                img.save(panel_path)
                panel_imgs.append(img)
                print(f"    ✓ Saved: {panel_path.name}")
                
                if is_character_sheet or (is_cover and idx == 0):
                    generator.character_references[panel_id] = img
                    print(f"    → Added to character references")
            else:
                print(f"    ✗ Failed to generate panel {idx+1}")
            
            time.sleep(1)
        
        if panel_imgs and not is_credits:
            page_img = Image.new("RGB", (1024, 1536), color="white")
            
            num_panels = len(panel_imgs)
            
            if num_panels == 1:
                page_img = panel_imgs[0].resize((1024, 1536), Image.Resampling.LANCZOS)
            
            elif num_panels == 2:
                top = panel_imgs[0].resize((1024, 768), Image.Resampling.LANCZOS)
                bottom = panel_imgs[1].resize((1024, 768), Image.Resampling.LANCZOS)
                page_img.paste(top, (0, 0))
                page_img.paste(bottom, (0, 768))
            
            elif num_panels == 3:
                top = panel_imgs[0].resize((1024, 512), Image.Resampling.LANCZOS)
                mid = panel_imgs[1].resize((1024, 512), Image.Resampling.LANCZOS)
                bottom = panel_imgs[2].resize((1024, 512), Image.Resampling.LANCZOS)
                page_img.paste(top, (0, 0))
                page_img.paste(mid, (0, 512))
                page_img.paste(bottom, (0, 1024))
            
            elif num_panels == 4:
                tl = panel_imgs[0].resize((512, 768), Image.Resampling.LANCZOS)
                tr = panel_imgs[1].resize((512, 768), Image.Resampling.LANCZOS)
                bl = panel_imgs[2].resize((512, 768), Image.Resampling.LANCZOS)
                br = panel_imgs[3].resize((512, 768), Image.Resampling.LANCZOS)
                page_img.paste(tl, (0, 0))
                page_img.paste(tr, (512, 0))
                page_img.paste(bl, (0, 768))
                page_img.paste(br, (512, 768))
            
            page_path = pages_dir / f"page_{page_num:02d}_{title.replace(' ', '_')}.png"
            page_img.save(page_path, dpi=(300, 300))
            page_images.append(page_img)
            print(f"  ✓ Page saved: {page_path.name}")
        
        print()
    
    print(f"{'='*70}")
    print(f"Creating PDF: {output_pdf}")
    print(f"{'='*70}\n")
    
    pdf_path = output_path / output_pdf
    pdf = canvas.Canvas(str(pdf_path), pagesize=A4)
    
    for idx, page_img in enumerate(page_images):
        print(f"  Adding page {idx+1}/{len(page_images)} to PDF...")
        generator.create_pdf_page(pdf, page_img, idx+1, len(page_images))
    
    pdf.save()
    
    print(f"\n{'='*70}")
    print(f"✓ DONE! PDF saved to: {pdf_path}")
    print(f"  Total pages: {len(page_images)}")
    print(f"  Character references used: {len(generator.character_references)}")
    print(f"{'='*70}\n")


if __name__ == "__main__":
    import sys
    
    config_file = sys.argv[1] if len(sys.argv) > 1 else "comic_config_advanced.yaml"
    output_pdf_name = sys.argv[2] if len(sys.argv) > 2 else "Hanh_Trinh_80_Nam.pdf"
    output_directory = sys.argv[3] if len(sys.argv) > 3 else "output_advanced"
    
    generate_comic_pdf(config_file, output_pdf_name, output_directory)

