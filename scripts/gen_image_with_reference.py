import os
import base64
import requests
from openai import OpenAI
from dotenv import load_dotenv
import sys

load_dotenv()

def encode_image(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode('utf-8')

def generate_with_reference(
    prompt,
    reference_image_path,
    output_path="output.png",
    model="gemini-2.5-flash"
):
    if not os.path.exists(reference_image_path):
        print(f"❌ Không tìm thấy file reference: {reference_image_path}")
        return None
    
    client = OpenAI(
        api_key=os.getenv("THUCCHIEN_API_KEY"),
        base_url=os.getenv("THUCCHIEN_BASE_URL")
    )
    
    base64_image = encode_image(reference_image_path)
    
    print(f"🎨 Đang tạo hình ảnh với reference...")
    print(f"📎 Reference: {reference_image_path}")
    print(f"📝 Prompt: {prompt[:100]}...")
    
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
                        "text": f"Using the character(s) shown in the reference image, create: {prompt}\n\nKeep the character appearance consistent with the reference. Style: anime/comic book style, clean composition, no text."
                    }
                ]
            }
        ],
        max_tokens=16000
    )
    
    content = response.choices[0].message.content.strip()
    
    if content.startswith("http"):
        img_response = requests.get(content)
        with open(output_path, 'wb') as f:
            f.write(img_response.content)
        print(f"✅ Đã lưu: {output_path}")
        return output_path
    else:
        print(f"⚠️  Response không phải URL. Content: {content[:200]}")
        return None

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python gen_image_with_reference.py <reference_image> <prompt> [output_path]")
        print("\nExample:")
        print("  python gen_image_with_reference.py character.png 'walking in Vietnamese street' scene.png")
        sys.exit(1)
    
    reference = sys.argv[1]
    prompt = sys.argv[2]
    output = sys.argv[3] if len(sys.argv) > 3 else "output_with_ref.png"
    
    generate_with_reference(prompt, reference, output)

