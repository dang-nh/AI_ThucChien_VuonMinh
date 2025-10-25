import os
import base64
from openai import OpenAI
from dotenv import load_dotenv
import sys

load_dotenv()

def encode_image(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode('utf-8')

def analyze_image(image_path, question="Mô tả chi tiết hình ảnh này"):
    if not os.path.exists(image_path):
        print(f"❌ Không tìm thấy file: {image_path}")
        return None
    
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
    if len(sys.argv) < 2:
        print("Usage: python analyze_image.py <image_path> [question]")
        print("\nExample:")
        print("  python analyze_image.py photo.jpg")
        print("  python analyze_image.py photo.jpg 'Đây là nhân vật gì?'")
        sys.exit(1)
    
    image_path = sys.argv[1]
    question = sys.argv[2] if len(sys.argv) > 2 else "Mô tả chi tiết hình ảnh này, bao gồm nhân vật, môi trường, màu sắc, và cảm xúc."
    
    print(f"🔍 Đang phân tích: {image_path}")
    print(f"❓ Câu hỏi: {question}\n")
    
    result = analyze_image(image_path, question)
    
    if result:
        print("📝 Kết quả phân tích:\n")
        print(result)
        print("\n✅ Hoàn thành!")

