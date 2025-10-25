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
        "Text Generation (Gemini Flash)": "gemini-2.5-flash",
        "Text Generation (Gemini Pro)": "gemini-2.5-pro",
        "Image Generation (Imagen)": "imagen-4.0-generate-001",
        "TTS": "gemini-2.5-flash-preview-tts"
    }
    
    for name, model in tests.items():
        try:
            if "tts" not in model and "imagen" not in model:
                response = client.chat.completions.create(
                    model=model,
                    messages=[{"role": "user", "content": "test"}],
                    max_tokens=10
                )
                print(f"✅ {name}: OK")
            else:
                print(f"⏭️  {name}: Bỏ qua test (cần parameters đặc biệt)")
        except Exception as e:
            error_msg = str(e)
            if "404" in error_msg:
                print(f"⚠️  {name}: Model không tồn tại")
            else:
                print(f"❌ {name}: {error_msg[:80]}")

if __name__ == "__main__":
    print("🔍 Đang kiểm tra kết nối với API...\n")
    test_connection()