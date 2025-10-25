import os
import requests
from openai import OpenAI
from dotenv import load_dotenv
import sys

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
    
    print(f"🎨 Đang tạo hình ảnh...")
    print(f"📝 Prompt: {prompt[:100]}...")
    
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
    if len(sys.argv) < 2:
        print("Usage: python gen_image_single.py <prompt> [output_path]")
        print("\nExample:")
        print("  python gen_image_single.py 'A beautiful Vietnamese landscape' output.png")
        sys.exit(1)
    
    prompt = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else "output.png"
    
    generate_image(prompt, output_path)

