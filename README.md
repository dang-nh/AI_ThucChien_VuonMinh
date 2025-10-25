# 🏆 BỘ CÔNG CỤ ĐẦY ĐỦ - CUỘC THI AI THỰC CHIẾN

> **Mục tiêu**: Copy và sử dụng ngay - không cần chỉnh sửa gì thêm!

---

## 📚 MỤC LỤC

1. [API Setup & Configuration](#1-api-setup--configuration)
2. [Scripts Cơ Bản](#2-scripts-cơ-bản)
3. [Text Generation Scripts](#3-text-generation-scripts)
4. [Image Generation Scripts](#4-image-generation-scripts)
5. [Audio/TTS Scripts](#5-audiotts-scripts)
6. [Video Generation Scripts](#6-video-generation-scripts)
7. [Prompts Quan Trọng](#7-prompts-quan-trọng)
8. [Backend/Frontend Templates](#8-backendfrontend-templates)
9. [Công Cụ Hỗ Trợ](#9-công-cụ-hỗ-trợ)
10. [Checklist Trước Khi Thi](#10-checklist-trước-khi-thi)

---

## 1. API SETUP & CONFIGURATION

### 1.1 Environment Variables (.env)
```bash
# File: .env
THUCCHIEN_API_KEY=sk-your-api-key-here
THUCCHIEN_BASE_URL=https://api.thucchien.ai/v1
```

### 1.2 Python Requirements
```txt
# File: requirements_competition.txt
openai>=1.0.0
requests>=2.31.0
pillow>=10.0.0
python-dotenv>=1.0.0
pyyaml>=6.0
aiohttp>=3.9.0
tqdm>=4.66.0
moviepy>=1.0.3
pydub>=0.25.1
```

### 1.3 Cài đặt nhanh
```bash
pip install -r requirements_competition.txt
```

---

## 2. SCRIPTS CƠ BẢN

### 2.1 Check Quota/Balance
```python
# File: check_quota.py
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def check_quota():
    client = OpenAI(
        api_key=os.getenv("THUCCHIEN_API_KEY"),
        base_url=os.getenv("THUCCHIEN_BASE_URL", "https://api.thucchien.ai/v1")
    )
    
    try:
        response = client.models.list()
        print("✅ API Key hợp lệ!")
        print(f"📊 Các model khả dụng: {len(response.data)} models")
        for model in response.data[:5]:
            print(f"  - {model.id}")
        return True
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        return False

if __name__ == "__main__":
    check_quota()
```

### 2.2 Test Connection
```python
# File: test_connection.py
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def test_connection():
    client = OpenAI(
        api_key=os.getenv("THUCCHIEN_API_KEY"),
        base_url=os.getenv("THUCCHIEN_BASE_URL")
    )
    
    tests = {
        "Text Generation": "gemini-2.0-flash-exp",
        "Image Generation": "imagen-3.0-generate-001",
        "TTS": "google/tts-1"
    }
    
    for name, model in tests.items():
        try:
            if "tts" not in model:
                response = client.chat.completions.create(
                    model=model,
                    messages=[{"role": "user", "content": "test"}],
                    max_tokens=10
                )
                print(f"✅ {name}: OK")
            else:
                print(f"⏭️  {name}: Bỏ qua test")
        except Exception as e:
            print(f"❌ {name}: {str(e)[:50]}")

if __name__ == "__main__":
    test_connection()
```

---

## 3. TEXT GENERATION SCRIPTS

### 3.1 Generate Text (Cơ bản)
```python
# File: gen_text_basic.py
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def generate_text(prompt, model="gemini-2.0-flash-exp", max_tokens=2000):
    client = OpenAI(
        api_key=os.getenv("THUCCHIEN_API_KEY"),
        base_url=os.getenv("THUCCHIEN_BASE_URL")
    )
    
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "Bạn là trợ lý AI chuyên nghiệp, luôn trả lời bằng tiếng Việt."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=max_tokens,
        temperature=0.7
    )
    
    return response.choices[0].message.content

if __name__ == "__main__":
    prompt = "Viết một đoạn mô tả về cuộc thi AI Thực Chiến 2025."
    result = generate_text(prompt)
    print(result)
```

### 3.2 Generate with Streaming
```python
# File: gen_text_stream.py
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def generate_text_stream(prompt, model="gemini-2.0-flash-exp"):
    client = OpenAI(
        api_key=os.getenv("THUCCHIEN_API_KEY"),
        base_url=os.getenv("THUCCHIEN_BASE_URL")
    )
    
    stream = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        stream=True
    )
    
    full_text = ""
    for chunk in stream:
        if chunk.choices[0].delta.content:
            content = chunk.choices[0].delta.content
            print(content, end="", flush=True)
            full_text += content
    print()
    
    return full_text

if __name__ == "__main__":
    result = generate_text_stream("Kể một câu chuyện ngắn về AI.")
```

### 3.3 Analyze Image with Vision Model
```python
# File: analyze_image.py
import os
import base64
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def encode_image(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode('utf-8')

def analyze_image(image_path, question="Mô tả chi tiết hình ảnh này"):
    client = OpenAI(
        api_key=os.getenv("THUCCHIEN_API_KEY"),
        base_url=os.getenv("THUCCHIEN_BASE_URL")
    )
    
    base64_image = encode_image(image_path)
    
    response = client.chat.completions.create(
        model="gemini-2.0-flash-exp",
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": question},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{base64_image}"
                        }
                    }
                ]
            }
        ]
    )
    
    return response.choices[0].message.content

if __name__ == "__main__":
    result = analyze_image("example.jpg", "Mô tả chi tiết nhân vật trong ảnh")
    print(result)
```

---

## 4. IMAGE GENERATION SCRIPTS

### 4.1 Generate Single Image
```python
# File: gen_image_single.py
import os
import requests
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def generate_image(
    prompt,
    output_path="output.png",
    model="imagen-3.0-generate-001",
    size="1024x1024",
    quality="standard"
):
    client = OpenAI(
        api_key=os.getenv("THUCCHIEN_API_KEY"),
        base_url=os.getenv("THUCCHIEN_BASE_URL")
    )
    
    response = client.images.generate(
        model=model,
        prompt=prompt,
        n=1,
        size=size,
        quality=quality
    )
    
    image_url = response.data[0].url
    
    img_response = requests.get(image_url)
    with open(output_path, 'wb') as f:
        f.write(img_response.content)
    
    print(f"✅ Đã lưu: {output_path}")
    return output_path

if __name__ == "__main__":
    generate_image(
        prompt="A beautiful Vietnamese landscape with rice fields at sunset, hyperrealistic",
        output_path="landscape.png"
    )
```

### 4.2 Batch Image Generation
```python
# File: gen_image_batch.py
import os
import requests
import time
from openai import OpenAI
from dotenv import load_dotenv
from tqdm import tqdm

load_dotenv()

def generate_images_batch(prompts_dict, output_dir="outputs"):
    os.makedirs(output_dir, exist_ok=True)
    
    client = OpenAI(
        api_key=os.getenv("THUCCHIEN_API_KEY"),
        base_url=os.getenv("THUCCHIEN_BASE_URL")
    )
    
    results = {}
    
    for name, prompt in tqdm(prompts_dict.items(), desc="Generating images"):
        try:
            response = client.images.generate(
                model="imagen-3.0-generate-001",
                prompt=prompt,
                n=1,
                size="1024x1024"
            )
            
            image_url = response.data[0].url
            output_path = os.path.join(output_dir, f"{name}.png")
            
            img_response = requests.get(image_url)
            with open(output_path, 'wb') as f:
                f.write(img_response.content)
            
            results[name] = output_path
            time.sleep(1)
            
        except Exception as e:
            print(f"❌ Lỗi với {name}: {e}")
            results[name] = None
    
    return results

if __name__ == "__main__":
    prompts = {
        "scene1": "Vietnamese girl, 12 years old, black hair, reading book",
        "scene2": "Old man with glasses, Vietnamese traditional ao dai",
        "scene3": "Hanoi street with flags, morning sunlight"
    }
    
    results = generate_images_batch(prompts)
    print(f"✅ Đã tạo {len([r for r in results.values() if r])} ảnh")
```

### 4.3 Image with Reference (Consistent Character)
```python
# File: gen_image_with_reference.py
import os
import base64
import requests
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def encode_image(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode('utf-8')

def generate_with_reference(
    prompt,
    reference_image_path,
    output_path="output.png",
    model="nano-banana"
):
    client = OpenAI(
        api_key=os.getenv("THUCCHIEN_API_KEY"),
        base_url=os.getenv("THUCCHIEN_BASE_URL")
    )
    
    base64_image = encode_image(reference_image_path)
    
    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/png;base64,{base64_image}"
                        }
                    },
                    {
                        "type": "text",
                        "text": f"Using the character(s) shown in the reference image, create: {prompt}"
                    }
                ]
            }
        ],
        max_tokens=16000
    )
    
    generated_url = response.choices[0].message.content.strip()
    
    if generated_url.startswith("http"):
        img_response = requests.get(generated_url)
        with open(output_path, 'wb') as f:
            f.write(img_response.content)
        print(f"✅ Đã lưu: {output_path}")
    
    return output_path

if __name__ == "__main__":
    generate_with_reference(
        prompt="The character is walking in a Vietnamese street with flags",
        reference_image_path="character_sheet.png",
        output_path="scene_with_character.png"
    )
```

---

## 5. AUDIO/TTS SCRIPTS

### 5.1 Text to Speech
```python
# File: gen_audio_tts.py
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def text_to_speech(
    text,
    output_path="output.mp3",
    voice="alloy",
    model="google/tts-1"
):
    client = OpenAI(
        api_key=os.getenv("THUCCHIEN_API_KEY"),
        base_url=os.getenv("THUCCHIEN_BASE_URL")
    )
    
    response = client.audio.speech.create(
        model=model,
        voice=voice,
        input=text
    )
    
    response.stream_to_file(output_path)
    print(f"✅ Đã lưu audio: {output_path}")
    return output_path

if __name__ == "__main__":
    text_to_speech(
        text="Xin chào, đây là cuộc thi AI Thực Chiến năm 2025.",
        output_path="greeting.mp3"
    )
```

### 5.2 Batch TTS Generation
```python
# File: gen_audio_batch.py
import os
import time
from openai import OpenAI
from dotenv import load_dotenv
from tqdm import tqdm

load_dotenv()

def generate_audio_batch(texts_dict, output_dir="audio_outputs"):
    os.makedirs(output_dir, exist_ok=True)
    
    client = OpenAI(
        api_key=os.getenv("THUCCHIEN_API_KEY"),
        base_url=os.getenv("THUCCHIEN_BASE_URL")
    )
    
    results = {}
    
    for name, text in tqdm(texts_dict.items(), desc="Generating audio"):
        try:
            output_path = os.path.join(output_dir, f"{name}.mp3")
            
            response = client.audio.speech.create(
                model="google/tts-1",
                voice="alloy",
                input=text
            )
            
            response.stream_to_file(output_path)
            results[name] = output_path
            time.sleep(0.5)
            
        except Exception as e:
            print(f"❌ Lỗi với {name}: {e}")
            results[name] = None
    
    return results

if __name__ == "__main__":
    texts = {
        "intro": "Chào mừng đến với truyện tranh AI",
        "scene1": "An đang đi dạo trên phố",
        "scene2": "Ông Lâm kể chuyện lịch sử"
    }
    
    results = generate_audio_batch(texts)
    print(f"✅ Đã tạo {len([r for r in results.values() if r])} file audio")
```

---

## 6. VIDEO GENERATION SCRIPTS

### 6.1 Generate Video (Veo 3)
```python
# File: gen_video_veo3.py
import os
import time
import requests
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def generate_video(
    prompt,
    output_path="output.mp4",
    duration=5,
    aspect_ratio="16:9"
):
    client = OpenAI(
        api_key=os.getenv("THUCCHIEN_API_KEY"),
        base_url=os.getenv("THUCCHIEN_BASE_URL")
    )
    
    print("🎬 Bước 1: Tạo yêu cầu video...")
    response = client.chat.completions.create(
        model="veo-3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        extra_body={
            "duration": duration,
            "aspect_ratio": aspect_ratio
        }
    )
    
    task_id = response.id
    print(f"📝 Task ID: {task_id}")
    
    print("⏳ Bước 2: Chờ xử lý video...")
    max_attempts = 60
    for attempt in range(max_attempts):
        status_response = client.chat.completions.retrieve(task_id)
        status = status_response.status
        
        print(f"  Attempt {attempt+1}/{max_attempts}: {status}")
        
        if status == "completed":
            video_url = status_response.result.video_url
            print(f"✅ Bước 3: Video đã sẵn sàng!")
            
            vid_response = requests.get(video_url)
            with open(output_path, 'wb') as f:
                f.write(vid_response.content)
            
            print(f"💾 Đã lưu: {output_path}")
            return output_path
        
        elif status == "failed":
            print(f"❌ Lỗi: {status_response.error}")
            return None
        
        time.sleep(10)
    
    print("⚠️ Timeout: Video chưa hoàn thành sau 10 phút")
    return None

if __name__ == "__main__":
    generate_video(
        prompt="A beautiful Vietnamese landscape with rice fields, birds flying, cinematic shot",
        output_path="landscape_video.mp4",
        duration=5
    )
```

---

## 7. PROMPTS QUAN TRỌNG

### 7.1 Character Design Prompts
```python
# File: prompts_character.py

PROMPTS_CHARACTER = {
    "character_sheet_base": """
Create a character design reference sheet showing:
- Full body view (front, side, back)
- Close-up face views (happy, sad, angry, surprised)
- Different poses and gestures
- Consistent style and proportions

Character details:
{character_description}

Style: {art_style}
Background: white or light gray
Layout: organized reference sheet format
""",
    
    "vietnamese_girl_12yo": """
Vietnamese girl, 12 years old:
- Black straight hair in ponytail
- Brown eyes, round face, gentle smile
- Wearing blue school uniform (white shirt, blue skirt)
- Height: 1.45m, slim build
- Personality: curious, cheerful, intelligent
- Accessories: small backpack, red ribbon in hair
""",
    
    "vietnamese_grandpa_70yo": """
Vietnamese elderly man, 70 years old:
- Gray hair, short style
- Wrinkled face with warm smile
- Round glasses with thin metal frame
- Wearing traditional Vietnamese ao dai (light blue)
- Height: 1.65m, slightly hunched posture
- Personality: wise, kind, storyteller
- Accessories: wooden cane, traditional hat
""",
    
    "consistent_character_continuation": """
[DO NOT describe character appearance again]

Scene: {scene_description}
Action: {action}
Setting: {setting}
Camera: {camera_angle}
Lighting: {lighting}
Mood: {mood}
Style: {art_style}, no text, clean composition
"""
}

PROMPTS_SCENE = {
    "vietnamese_street": """
Vietnamese urban street scene:
- Red flags with yellow star hanging
- Traditional shop houses with French colonial architecture
- Motorbikes parked along sidewalk
- Green trees, power lines overhead
- Morning sunlight, warm atmosphere
- Clean and vibrant colors
""",
    
    "family_home": """
Vietnamese family home interior:
- Wooden furniture, traditional style
- Ancestor altar with incense
- Family photos on wall
- Ceiling fan, warm lighting
- Cozy and lived-in atmosphere
""",
    
    "historical_square": """
Ba Dinh Square, Hanoi:
- Ho Chi Minh Mausoleum in background
- Wide open plaza with red granite
- Vietnamese flags waving
- Crowds of people (respectful composition)
- Blue sky, dramatic clouds
- Patriotic and solemn mood
"""
}

PROMPTS_STYLE = {
    "comic_book": "comic book style, cel-shading, bold outlines, vibrant colors, clean composition",
    "anime": "anime style, detailed features, expressive eyes, dynamic poses, clean linework",
    "semi_realistic": "semi-realistic art style, detailed but stylized, good composition, professional quality",
    "watercolor": "watercolor painting style, soft colors, artistic brush strokes, dreamy atmosphere"
}
```

### 7.2 Story Generation Prompts
```python
# File: prompts_story.py

PROMPTS_STORY = {
    "comic_story_structure": """
Tạo kịch bản truyện tranh 8 trang về chủ đề: {theme}

Yêu cầu:
- Cốt truyện rõ ràng: Mở đầu → Phát triển → Cao trào → Kết thúc
- Nhân vật chính: 2-3 nhân vật với tính cách riêng biệt
- Mỗi trang: 2-4 panel
- Mỗi panel: Mô tả cảnh, hành động, tâm trạng, góc máy
- Phù hợp với độ tuổi: {target_age}
- Độ dài: Khoảng {num_pages} trang

Format trả về:
Page 1: [Tiêu đề]
  Panel 1:
    - Scene: ...
    - Characters: ...
    - Action: ...
    - Dialogue: ...
    - Camera: ...
  Panel 2: ...

Page 2: ...
""",
    
    "infographic_content": """
Tạo nội dung cho Infographic về: {topic}

Yêu cầu:
- Tiêu đề chính và phụ đề hấp dẫn
- 5-7 phần nội dung chính
- Mỗi phần: Tiêu đề + 3-5 điểm chính (ngắn gọn, dễ hiểu)
- Thống kê số liệu cụ thể (nếu có)
- Kết luận hoặc call-to-action
- Ngôn ngữ: {language}
- Phong cách: {style}

Format trả về JSON:
{
  "title": "...",
  "subtitle": "...",
  "sections": [
    {
      "title": "...",
      "icon": "...",
      "points": ["...", "...", "..."]
    }
  ],
  "statistics": {...},
  "conclusion": "..."
}
""",
    
    "video_script": """
Tạo kịch bản video ngắn về: {topic}

Thời lượng: {duration} giây
Phong cách: {style}

Yêu cầu:
- Hook (0-5s): Thu hút người xem ngay từ đầu
- Main content (5-{duration-5}s): Nội dung chính, rõ ràng, súc tích
- Outro ({duration-5}-{duration}s): Kết thúc ấn tượng, CTA

Mỗi phân cảnh bao gồm:
- Visual description (mô tả hình ảnh chi tiết)
- Audio/Narration (nội dung lồng tiếng)
- On-screen text (chữ hiển thị)
- Duration (thời lượng)

Format trả về:
Scene 1 (0-5s):
  Visual: ...
  Audio: ...
  Text: ...

Scene 2 (5-10s):
  ...
"""
}
```

### 7.3 Analysis Prompts
```python
# File: prompts_analysis.py

PROMPTS_ANALYSIS = {
    "image_description": """
Phân tích chi tiết hình ảnh này theo các khía cạnh sau:

1. Tổng quan:
   - Chủ đề chính
   - Bố cục tổng thể
   - Phong cách nghệ thuật

2. Nhân vật (nếu có):
   - Số lượng
   - Mô tả ngoại hình chi tiết
   - Trang phục, phụ kiện
   - Biểu cảm, hành động
   - Vị trí trong khung hình

3. Môi trường:
   - Địa điểm
   - Thời gian (ngày/đêm, mùa)
   - Thời tiết, ánh sáng
   - Đồ vật, chi tiết môi trường

4. Màu sắc và ánh sáng:
   - Bảng màu chủ đạo
   - Nguồn sáng
   - Bóng đổ, độ tương phản

5. Cảm xúc và thông điệp:
   - Tâm trạng tổng thể
   - Thông điệp muốn truyền tải

Trả lời bằng tiếng Việt, chi tiết và chuyên nghiệp.
""",
    
    "content_synthesis": """
Tổng hợp nội dung từ các nguồn sau về chủ đề: {topic}

Nguồn:
{sources}

Yêu cầu:
1. Tóm tắt nội dung chính của từng nguồn
2. So sánh và đối chiếu các quan điểm
3. Tổng hợp thành bài viết mạch lạc, logic
4. Highlight các thông tin quan trọng
5. Kết luận và nhận định tổng thể

Độ dài: {word_count} từ
Phong cách: {style}
Ngôn ngữ: Tiếng Việt
""",
    
    "competitor_analysis": """
Phân tích và đánh giá bài dự thi:

File: {submission_file}

Tiêu chí đánh giá:
1. Tính sáng tạo (0-25 điểm)
   - Độ độc đáo của ý tưởng
   - Cách tiếp cận mới mẻ
   
2. Kỹ thuật (0-25 điểm)
   - Chất lượng kỹ thuật
   - Sử dụng công nghệ
   
3. Thẩm mỹ (0-25 điểm)
   - Tính nghệ thuật
   - Bố cục, màu sắc
   
4. Nội dung (0-25 điểm)
   - Độ phù hợp với đề bài
   - Thông điệp rõ ràng

Yêu cầu:
- Đánh giá khách quan
- Chỉ ra điểm mạnh và điểm yếu
- Đề xuất cải thiện
- Cho điểm tổng (0-100)

Trả lời bằng tiếng Việt.
"""
}
```

---

## 8. BACKEND/FRONTEND TEMPLATES

### 8.1 Flask Backend
```python
# File: backend_flask.py
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os
from openai import OpenAI
from dotenv import load_dotenv
import base64
import io

load_dotenv()

app = Flask(__name__)
CORS(app)

client = OpenAI(
    api_key=os.getenv("THUCCHIEN_API_KEY"),
    base_url=os.getenv("THUCCHIEN_BASE_URL")
)

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "ok", "message": "Server is running"})

@app.route('/api/generate-text', methods=['POST'])
def generate_text():
    data = request.json
    prompt = data.get('prompt', '')
    model = data.get('model', 'gemini-2.0-flash-exp')
    
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=data.get('max_tokens', 2000)
        )
        
        return jsonify({
            "success": True,
            "text": response.choices[0].message.content
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/generate-image', methods=['POST'])
def generate_image():
    data = request.json
    prompt = data.get('prompt', '')
    
    try:
        response = client.images.generate(
            model="imagen-3.0-generate-001",
            prompt=prompt,
            n=1,
            size="1024x1024"
        )
        
        return jsonify({
            "success": True,
            "image_url": response.data[0].url
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/generate-audio', methods=['POST'])
def generate_audio():
    data = request.json
    text = data.get('text', '')
    
    try:
        response = client.audio.speech.create(
            model="google/tts-1",
            voice="alloy",
            input=text
        )
        
        audio_bytes = io.BytesIO()
        for chunk in response.iter_bytes():
            audio_bytes.write(chunk)
        audio_bytes.seek(0)
        
        return send_file(
            audio_bytes,
            mimetype='audio/mpeg',
            as_attachment=True,
            download_name='audio.mp3'
        )
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
```

### 8.2 Simple HTML Frontend
```html
<!-- File: frontend_simple.html -->
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Thực Chiến - Demo</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 900px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            padding: 40px;
        }
        
        h1 {
            color: #667eea;
            text-align: center;
            margin-bottom: 30px;
            font-size: 2.5em;
        }
        
        .tabs {
            display: flex;
            gap: 10px;
            margin-bottom: 30px;
            border-bottom: 2px solid #eee;
        }
        
        .tab {
            padding: 12px 24px;
            background: none;
            border: none;
            cursor: pointer;
            font-size: 16px;
            color: #666;
            transition: all 0.3s;
            border-bottom: 3px solid transparent;
        }
        
        .tab.active {
            color: #667eea;
            border-bottom-color: #667eea;
        }
        
        .tab-content {
            display: none;
        }
        
        .tab-content.active {
            display: block;
        }
        
        textarea, input {
            width: 100%;
            padding: 15px;
            border: 2px solid #eee;
            border-radius: 10px;
            font-size: 14px;
            margin-bottom: 15px;
            font-family: inherit;
        }
        
        textarea {
            min-height: 150px;
            resize: vertical;
        }
        
        button.generate {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 15px 40px;
            border-radius: 10px;
            font-size: 16px;
            cursor: pointer;
            transition: transform 0.2s;
            width: 100%;
        }
        
        button.generate:hover {
            transform: translateY(-2px);
        }
        
        button.generate:disabled {
            opacity: 0.6;
            cursor: not-allowed;
        }
        
        .result {
            margin-top: 30px;
            padding: 20px;
            background: #f8f9fa;
            border-radius: 10px;
            display: none;
        }
        
        .result.show {
            display: block;
        }
        
        .loader {
            border: 3px solid #f3f3f3;
            border-top: 3px solid #667eea;
            border-radius: 50%;
            width: 40px;
            height: 40px;
            animation: spin 1s linear infinite;
            margin: 20px auto;
            display: none;
        }
        
        .loader.show {
            display: block;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        img {
            max-width: 100%;
            border-radius: 10px;
            margin-top: 15px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🤖 AI Thực Chiến Demo</h1>
        
        <div class="tabs">
            <button class="tab active" onclick="switchTab('text')">📝 Text</button>
            <button class="tab" onclick="switchTab('image')">🎨 Image</button>
            <button class="tab" onclick="switchTab('audio')">🎵 Audio</button>
        </div>
        
        <!-- Text Generation Tab -->
        <div id="tab-text" class="tab-content active">
            <textarea id="text-prompt" placeholder="Nhập prompt của bạn...">Viết một bài thơ ngắn về mùa thu Hà Nội.</textarea>
            <button class="generate" onclick="generateText()">Tạo Text</button>
            <div class="loader" id="text-loader"></div>
            <div class="result" id="text-result"></div>
        </div>
        
        <!-- Image Generation Tab -->
        <div id="tab-image" class="tab-content">
            <textarea id="image-prompt" placeholder="Nhập prompt của bạn...">A beautiful Vietnamese girl, 12 years old, black hair, blue school uniform, smiling, anime style</textarea>
            <button class="generate" onclick="generateImage()">Tạo Image</button>
            <div class="loader" id="image-loader"></div>
            <div class="result" id="image-result"></div>
        </div>
        
        <!-- Audio Generation Tab -->
        <div id="tab-audio" class="tab-content">
            <textarea id="audio-text" placeholder="Nhập văn bản cần chuyển thành giọng nói...">Xin chào, đây là demo của cuộc thi AI Thực Chiến.</textarea>
            <button class="generate" onclick="generateAudio()">Tạo Audio</button>
            <div class="loader" id="audio-loader"></div>
            <div class="result" id="audio-result"></div>
        </div>
    </div>
    
    <script>
        const API_BASE = 'http://localhost:5000/api';
        
        function switchTab(tabName) {
            document.querySelectorAll('.tab').forEach(tab => tab.classList.remove('active'));
            document.querySelectorAll('.tab-content').forEach(content => content.classList.remove('active'));
            
            event.target.classList.add('active');
            document.getElementById(`tab-${tabName}`).classList.add('active');
        }
        
        async function generateText() {
            const prompt = document.getElementById('text-prompt').value;
            const loader = document.getElementById('text-loader');
            const result = document.getElementById('text-result');
            
            loader.classList.add('show');
            result.classList.remove('show');
            
            try {
                const response = await fetch(`${API_BASE}/generate-text`, {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({prompt})
                });
                
                const data = await response.json();
                
                if (data.success) {
                    result.innerHTML = `<strong>Kết quả:</strong><br><br>${data.text.replace(/\n/g, '<br>')}`;
                    result.classList.add('show');
                } else {
                    result.innerHTML = `<strong style="color: red;">Lỗi:</strong> ${data.error}`;
                    result.classList.add('show');
                }
            } catch (error) {
                result.innerHTML = `<strong style="color: red;">Lỗi:</strong> ${error.message}`;
                result.classList.add('show');
            } finally {
                loader.classList.remove('show');
            }
        }
        
        async function generateImage() {
            const prompt = document.getElementById('image-prompt').value;
            const loader = document.getElementById('image-loader');
            const result = document.getElementById('image-result');
            
            loader.classList.add('show');
            result.classList.remove('show');
            
            try {
                const response = await fetch(`${API_BASE}/generate-image`, {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({prompt})
                });
                
                const data = await response.json();
                
                if (data.success) {
                    result.innerHTML = `<strong>Kết quả:</strong><br><img src="${data.image_url}" alt="Generated Image">`;
                    result.classList.add('show');
                } else {
                    result.innerHTML = `<strong style="color: red;">Lỗi:</strong> ${data.error}`;
                    result.classList.add('show');
                }
            } catch (error) {
                result.innerHTML = `<strong style="color: red;">Lỗi:</strong> ${error.message}`;
                result.classList.add('show');
            } finally {
                loader.classList.remove('show');
            }
        }
        
        async function generateAudio() {
            const text = document.getElementById('audio-text').value;
            const loader = document.getElementById('audio-loader');
            const result = document.getElementById('audio-result');
            
            loader.classList.add('show');
            result.classList.remove('show');
            
            try {
                const response = await fetch(`${API_BASE}/generate-audio`, {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({text})
                });
                
                if (response.ok) {
                    const blob = await response.blob();
                    const url = URL.createObjectURL(blob);
                    result.innerHTML = `<strong>Kết quả:</strong><br><audio controls><source src="${url}" type="audio/mpeg"></audio>`;
                    result.classList.add('show');
                } else {
                    const data = await response.json();
                    result.innerHTML = `<strong style="color: red;">Lỗi:</strong> ${data.error}`;
                    result.classList.add('show');
                }
            } catch (error) {
                result.innerHTML = `<strong style="color: red;">Lỗi:</strong> ${error.message}`;
                result.classList.add('show');
            } finally {
                loader.classList.remove('show');
            }
        }
    </script>
</body>
</html>
```

---

## 9. CÔNG CỤ HỖ TRỢ

### 9.1 FFmpeg Commands
```bash
# File: ffmpeg_commands.sh

# Nối video
ffmpeg -f concat -safe 0 -i filelist.txt -c copy output.mp4

# Thay đổi resolution
ffmpeg -i input.mp4 -vf scale=1920:1080 output.mp4

# Thêm audio vào video
ffmpeg -i video.mp4 -i audio.mp3 -c:v copy -c:a aac output.mp4

# Crop video
ffmpeg -i input.mp4 -vf "crop=1920:1080:0:0" output.mp4

# Tăng/giảm tốc độ
ffmpeg -i input.mp4 -filter:v "setpts=0.5*PTS" output.mp4  # 2x speed
ffmpeg -i input.mp4 -filter:v "setpts=2.0*PTS" output.mp4  # 0.5x speed

# Extract audio from video
ffmpeg -i input.mp4 -vn -acodec libmp3lame audio.mp3

# Convert image sequence to video
ffmpeg -framerate 30 -pattern_type glob -i '*.png' -c:v libx264 output.mp4

# Add subtitles
ffmpeg -i input.mp4 -vf subtitles=subs.srt output.mp4
```

### 9.2 Image Processing Utilities
```python
# File: image_utils.py
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import os

def resize_image(input_path, output_path, width, height):
    img = Image.open(input_path)
    img_resized = img.resize((width, height), Image.Resampling.LANCZOS)
    img_resized.save(output_path)
    return output_path

def crop_image(input_path, output_path, left, top, right, bottom):
    img = Image.open(input_path)
    img_cropped = img.crop((left, top, right, bottom))
    img_cropped.save(output_path)
    return output_path

def add_text_to_image(
    image_path,
    text,
    output_path,
    position=(50, 50),
    font_size=40,
    color=(255, 255, 255),
    font_path=None
):
    img = Image.open(image_path)
    draw = ImageDraw.Draw(img)
    
    if font_path:
        font = ImageFont.truetype(font_path, font_size)
    else:
        font = ImageFont.load_default()
    
    draw.text(position, text, fill=color, font=font)
    img.save(output_path)
    return output_path

def create_grid(image_paths, output_path, cols=2, padding=10):
    images = [Image.open(path) for path in image_paths]
    
    w, h = images[0].size
    rows = (len(images) + cols - 1) // cols
    
    grid_w = cols * w + (cols + 1) * padding
    grid_h = rows * h + (rows + 1) * padding
    
    grid = Image.new('RGB', (grid_w, grid_h), color=(255, 255, 255))
    
    for idx, img in enumerate(images):
        row = idx // cols
        col = idx % cols
        x = col * w + (col + 1) * padding
        y = row * h + (row + 1) * padding
        grid.paste(img, (x, y))
    
    grid.save(output_path)
    return output_path

def apply_filter(input_path, output_path, filter_type='SHARPEN'):
    img = Image.open(input_path)
    
    filters = {
        'BLUR': ImageFilter.BLUR,
        'SHARPEN': ImageFilter.SHARPEN,
        'SMOOTH': ImageFilter.SMOOTH,
        'EDGE_ENHANCE': ImageFilter.EDGE_ENHANCE
    }
    
    if filter_type in filters:
        img_filtered = img.filter(filters[filter_type])
        img_filtered.save(output_path)
        return output_path
    
    return None

def adjust_brightness(input_path, output_path, factor=1.5):
    img = Image.open(input_path)
    enhancer = ImageEnhance.Brightness(img)
    img_enhanced = enhancer.enhance(factor)
    img_enhanced.save(output_path)
    return output_path

def convert_to_pdf(image_paths, output_pdf):
    images = [Image.open(path).convert('RGB') for path in image_paths]
    images[0].save(output_pdf, save_all=True, append_images=images[1:])
    return output_pdf
```

### 9.3 File Management
```python
# File: file_utils.py
import os
import shutil
import json
from datetime import datetime

def create_project_structure(base_dir="competition_project"):
    dirs = [
        "scripts",
        "prompts",
        "outputs/images",
        "outputs/audio",
        "outputs/video",
        "outputs/final",
        "assets/fonts",
        "assets/templates",
        "logs"
    ]
    
    for dir_path in dirs:
        full_path = os.path.join(base_dir, dir_path)
        os.makedirs(full_path, exist_ok=True)
        print(f"✅ Created: {full_path}")
    
    return base_dir

def save_metadata(output_path, metadata):
    meta_path = output_path + ".meta.json"
    with open(meta_path, 'w', encoding='utf-8') as f:
        json.dump(metadata, f, ensure_ascii=False, indent=2)
    return meta_path

def log_activity(activity, log_file="logs/activity.log"):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] {activity}\n"
    
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(log_entry)
    
    print(log_entry.strip())

def backup_files(source_dir, backup_dir=None):
    if not backup_dir:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_dir = f"backup_{timestamp}"
    
    shutil.copytree(source_dir, backup_dir)
    print(f"✅ Backed up to: {backup_dir}")
    return backup_dir

def clean_temp_files(temp_dir="temp"):
    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir)
        print(f"🧹 Cleaned: {temp_dir}")
```

---

## 10. CHECKLIST TRƯỚC KHI THI

### ✅ API & Authentication
- [ ] API Key đã được set trong `.env`
- [ ] Test connection thành công
- [ ] Check quota/balance còn đủ
- [ ] Biết cách xử lý rate limit

### ✅ Scripts & Tools
- [ ] Tất cả scripts đã test và chạy OK
- [ ] Có backup của tất cả code
- [ ] Requirements.txt đầy đủ
- [ ] Môi trường conda/venv đã setup

### ✅ Prompts
- [ ] Đã chuẩn bị prompts cho từng dạng đề
- [ ] Test prompts với API thực tế
- [ ] Có variations cho mỗi prompt
- [ ] Lưu prompts vào file để tái sử dụng

### ✅ Assets
- [ ] Fonts tiếng Việt đã có sẵn
- [ ] Templates (nếu cần) đã chuẩn bị
- [ ] Reference images (nếu cần)
- [ ] Example outputs để tham khảo

### ✅ Output Quality
- [ ] Biết cách kiểm tra resolution/DPI
- [ ] Biết cách optimize file size
- [ ] Có công cụ edit/adjust outputs
- [ ] Format files đúng yêu cầu đề bài

### ✅ Troubleshooting
- [ ] Biết cách xử lý lỗi API
- [ ] Có retry mechanism
- [ ] Biết cách debug nhanh
- [ ] Có plan B nếu API down

### ✅ Submission
- [ ] Biết format nộp bài
- [ ] Đặt tên file theo quy định
- [ ] Kiểm tra file trước khi nộp
- [ ] Backup trước khi nộp

---

## 🎯 CHIẾN LƯỢC THI ĐẤU

### Khi Nhận Đề Bài:
1. **Đọc kỹ yêu cầu** (5 phút)
   - Format output
   - Kích thước, resolution
   - Nội dung cụ thể
   - Deadline

2. **Phân tích và lên kế hoạch** (10 phút)
   - Chia nhỏ công việc
   - Ưu tiên các phần quan trọng
   - Estimate thời gian mỗi phần

3. **Setup và test** (10 phút)
   - Copy scripts cần thiết
   - Test API với prompt đơn giản
   - Tạo cấu trúc thư mục

4. **Execution** (60-80% thời gian)
   - Tạo content chất lượng cao
   - Iterate và improve
   - Backup thường xuyên

5. **Review và polish** (15-20% thời gian)
   - Kiểm tra kỹ output
   - Điều chỉnh chi tiết
   - Đảm bảo đáp ứng yêu cầu

6. **Submission** (5 phút)
   - Double check format
   - Nộp bài
   - Confirm đã nộp thành công

---

## 📞 HỖ TRỢ & TÀI LIỆU

### Official Docs:
- **API Docs**: https://docs.thucchien.ai/docs/user-guide
- **Competition**: https://thucchien.ai
- **Discord/Forum**: (nếu có)

### Troubleshooting:
- Lỗi API: Kiểm tra key, rate limit, format request
- Lỗi Output: Kiểm tra prompt, parameters
- Lỗi Technical: Logs, error messages

---

**Chúc bạn thi đấu thành công! 🚀**

_Last updated: 2025-01-24_

