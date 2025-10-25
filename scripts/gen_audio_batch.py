import os
import time
from openai import OpenAI
from dotenv import load_dotenv
from tqdm import tqdm

load_dotenv()

def generate_audio_batch(texts_dict, output_dir="audio_outputs", voice="alloy", delay=1):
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
                model="gemini-2.5-flash-preview-tts",
                voice=voice,
                input=text
            )
            
            response.stream_to_file(output_path)
            results[name] = output_path
            time.sleep(delay)
            
        except Exception as e:
            print(f"\n❌ Lỗi với {name}: {e}")
            results[name] = None
    
    return results

if __name__ == "__main__":
    texts = {
        "intro": "Chào mừng bạn đến với truyện tranh về kỷ niệm 80 năm Quốc khánh Việt Nam.",
        "scene1": "An đang đi dạo trên phố cùng ông Lâm vào một buổi sáng đẹp trời.",
        "scene2": "Ông Lâm bắt đầu kể về những kỷ niệm xưa trong ngày lễ độc lập.",
        "scene3": "Họ đến quảng trường Ba Đình, nơi có lễ kỷ niệm trọng đại.",
        "scene4": "An cảm thấy tự hào về đất nước và lịch sử của dân tộc.",
        "outro": "Và thế là hành trình của An và ông Lâm đã kết thúc. Hẹn gặp lại các bạn!"
    }
    
    print(f"🎵 Đang tạo {len(texts)} file audio...\n")
    results = generate_audio_batch(texts, output_dir="audio_batch")
    
    success_count = len([r for r in results.values() if r])
    print(f"\n✅ Hoàn thành! Đã tạo {success_count}/{len(texts)} file audio")
    
    print("\n📁 Kết quả:")
    for name, path in results.items():
        status = "✅" if path else "❌"
        print(f"  {status} {name}: {path if path else 'Failed'}")

