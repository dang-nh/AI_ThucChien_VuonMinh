import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def generate_text(prompt, model="gemini-2.0-flash-exp", max_tokens=2000, temperature=0.7):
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
        temperature=temperature
    )
    
    return response.choices[0].message.content

if __name__ == "__main__":
    prompt = """
    Viết một đoạn mô tả ngắn (khoảng 200 từ) về cuộc thi AI Thực Chiến 2025.
    Bao gồm: mục đích, đối tượng tham gia, và lợi ích của cuộc thi.
    """
    
    print("📝 Đang tạo văn bản...\n")
    result = generate_text(prompt)
    print(result)
    print(f"\n✅ Hoàn thành! Độ dài: {len(result)} ký tự")

