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
        print("\n🎯 Danh sách models:")
        for model in response.data:
            print(f"  - {model.id}")
        return True
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        return False

if __name__ == "__main__":
    check_quota()

