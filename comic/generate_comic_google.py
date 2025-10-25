import os
import yaml
import base64
import requests
import subprocess
from pathlib import Path
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont
import time


class GoogleComicGenerator:
    def __init__(self, gemini_api_key, use_tts=False):
        self.gemini_api_key = gemini_api_key
        self.use_tts = use_tts
        self.base_url = "https://generativelanguage.googleapis.com/v1beta"
        self.tts_url = "https://texttospeech.googleapis.com/v1/text:synthesize"
        self.gcloud_token = None
        
        if use_tts:
            self._init_gcloud_token()
    
    def _init_gcloud_token(self):
        try:
            result = subprocess.run(
                ["gcloud", "auth", "application-default", "print-access-token"],
                capture_output=True,
                text=True,
                check=True
            )
            self.gcloud_token = result.stdout.strip()
            print("✓ Google Cloud TTS token initialized")
        except Exception as e:
            print(f"✗ Failed to get gcloud token: {e}")
            self.use_tts = False
    
    def generate_image_gemini_flash(self, prompt, retry=3):
        url = f"{self.base_url}/models/gemini-2.5-flash-image:generateContent"
        headers = {
            "x-goog-api-key": self.gemini_api_key,
            "Content-Type": "application/json"
        }
        payload = {
            "contents": [{
                "parts": [{"text": prompt}]
            }]
        }
        
        for attempt in range(retry):
            try:
                response = requests.post(url, headers=headers, json=payload, timeout=120)
                response.raise_for_status()
                result = response.json()
                
                candidates = result.get("candidates", [])
                if not candidates:
                    raise ValueError("No candidates in response")
                
                parts = candidates[0].get("content", {}).get("parts", [])
                for part in parts:
                    if "inlineData" in part:
                        b64_data = part["inlineData"]["data"]
                        image_bytes = base64.b64decode(b64_data)
                        return Image.open(BytesIO(image_bytes))
                
                raise ValueError("No inlineData found in response")
            
            except Exception as e:
                print(f"  Attempt {attempt+1}/{retry} failed: {e}")
                if attempt < retry - 1:
                    time.sleep(2 ** attempt)
                else:
                    return None
        
        return None
    
    def generate_tts(self, text, output_path, voice_name="vi-VN-Neural2-A", speaking_rate=0.98):
        if not self.use_tts or not self.gcloud_token:
            print("  TTS disabled or token not available")
            return False
        
        headers = {
            "Authorization": f"Bearer {self.gcloud_token}",
            "Content-Type": "application/json"
        }
        payload = {
            "input": {"text": text},
            "voice": {
                "languageCode": "vi-VN",
                "name": voice_name
            },
            "audioConfig": {
                "audioEncoding": "MP3",
                "speakingRate": speaking_rate
            }
        }
        
        try:
            response = requests.post(self.tts_url, headers=headers, json=payload, timeout=60)
            response.raise_for_status()
            result = response.json()
            
            audio_content = result.get("audioContent")
            if not audio_content:
                raise ValueError("No audioContent in response")
            
            audio_bytes = base64.b64decode(audio_content)
            with open(output_path, "wb") as f:
                f.write(audio_bytes)
            
            return True
        
        except Exception as e:
            print(f"  TTS generation failed: {e}")
            return False
    
    def build_panel_prompt(self, panel_config):
        page = panel_config.get("page", 1)
        panel_num = panel_config.get("panel", 1)
        scene_focus = panel_config.get("scene_focus", "")
        setting = panel_config.get("setting", "")
        action_mood = panel_config.get("action_mood", "")
        camera = panel_config.get("camera", "medium shot, eye-level")
        lighting = panel_config.get("lighting", "warm natural light")
        characters = panel_config.get("characters", "")
        style = panel_config.get("style", "clean cel-shading comic style, A4 vertical, high detail, no text, no logos")
        
        prompt_parts = []
        
        if scene_focus:
            prompt_parts.append(f"Scene focus: {scene_focus}")
        if setting:
            prompt_parts.append(f"Setting: {setting}")
        if action_mood:
            prompt_parts.append(f"Action/Mood: {action_mood}")
        if camera:
            prompt_parts.append(f"Camera: {camera}")
        if lighting:
            prompt_parts.append(f"Lighting: {lighting}")
        if characters:
            prompt_parts.append(f"Characters: {characters}")
        if style:
            prompt_parts.append(f"Style: {style}")
        
        prompt = "; ".join(prompt_parts)
        
        return prompt
    
    def create_a4_canvas(self):
        return Image.new("RGB", (1024, 1536), color="white")
    
    def paste_panel_to_page(self, page_img, panel_img, position=(0, 0), size=None):
        if size:
            panel_img = panel_img.resize(size, Image.Resampling.LANCZOS)
        page_img.paste(panel_img, position)
        return page_img


def load_config(config_path):
    with open(config_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def generate_comic_from_config(config_path, output_dir="output"):
    config = load_config(config_path)
    
    gemini_api_key = "AIzaSyAYl_wQM8yMHUL-jZg2zuiq-XwmyA88Ye0"
    if not gemini_api_key:
        raise ValueError("GEMINI_API_KEY environment variable not set")
    
    use_tts = config.get("enable_tts", False)
    generator = GoogleComicGenerator(gemini_api_key, use_tts=use_tts)
    
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    
    panels_dir = output_path / "panels"
    panels_dir.mkdir(exist_ok=True)
    
    pages_dir = output_path / "pages"
    pages_dir.mkdir(exist_ok=True)
    
    audio_dir = output_path / "audio"
    if use_tts:
        audio_dir.mkdir(exist_ok=True)
    
    print(f"\n{'='*60}")
    print(f"GOOGLE COMIC GENERATOR")
    print(f"{'='*60}\n")
    
    pages = config.get("pages", [])
    
    for page_data in pages:
        page_num = page_data.get("page", 1)
        title = page_data.get("title", f"Page {page_num}")
        panels = page_data.get("panels", [])
        narration = page_data.get("narration", "")
        
        print(f"[Page {page_num}] {title}")
        print("-" * 60)
        
        panel_images = []
        
        for idx, panel_config in enumerate(panels):
            panel_id = f"p{page_num}_panel{idx+1}"
            print(f"  Generating panel {idx+1}/{len(panels)}...")
            
            prompt = generator.build_panel_prompt(panel_config)
            
            img = generator.generate_image_gemini_flash(prompt)
            
            if img:
                panel_path = panels_dir / f"{panel_id}.png"
                img.save(panel_path)
                panel_images.append(img)
                print(f"    ✓ Saved: {panel_path}")
            else:
                print(f"    ✗ Failed to generate panel {idx+1}")
        
        if panel_images:
            page_img = generator.create_a4_canvas()
            
            if len(panel_images) == 1:
                page_img = panel_images[0].resize((1024, 1536), Image.Resampling.LANCZOS)
            
            elif len(panel_images) == 2:
                top_panel = panel_images[0].resize((1024, 768), Image.Resampling.LANCZOS)
                bottom_panel = panel_images[1].resize((1024, 768), Image.Resampling.LANCZOS)
                page_img.paste(top_panel, (0, 0))
                page_img.paste(bottom_panel, (0, 768))
            
            elif len(panel_images) >= 3:
                panel_height = 1536 // len(panel_images)
                for i, panel in enumerate(panel_images):
                    resized = panel.resize((1024, panel_height), Image.Resampling.LANCZOS)
                    page_img.paste(resized, (0, i * panel_height))
            
            page_path = pages_dir / f"page_{page_num:02d}_{title.replace(' ', '_')}.png"
            page_img.save(page_path, dpi=(300, 300))
            print(f"  ✓ Page saved: {page_path}")
        
        if use_tts and narration:
            audio_path = audio_dir / f"narration_page_{page_num:02d}.mp3"
            print(f"  Generating TTS for page {page_num}...")
            success = generator.generate_tts(narration, audio_path)
            if success:
                print(f"    ✓ Audio saved: {audio_path}")
        
        print()
    
    print(f"{'='*60}")
    print(f"DONE! Output saved to: {output_path}")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    import sys
    
    config_file = sys.argv[1] if len(sys.argv) > 1 else "comic_config_advanced.yaml"
    output_directory = sys.argv[2] if len(sys.argv) > 2 else "output"
    
    generate_comic_from_config(config_file, output_directory)

