import os
from openai import OpenAI
from dotenv import load_dotenv
import sys

load_dotenv()

def text_to_speech(
    text,
    output_path="output.mp3",
    voice="alloy",
    model="gemini-2.5-flash-preview-tts"
):
    client = OpenAI(
        api_key=os.getenv("THUCCHIEN_API_KEY"),
        base_url=os.getenv("THUCCHIEN_BASE_URL")
    )
    
    print(f"🎵 Đang tạo audio...")
    print(f"📝 Text: {text[:100]}...")
    
    response = client.audio.speech.create(
        model=model,
        voice=voice,
        input=text
    )
    
    response.stream_to_file(output_path)
    print(f"✅ Đã lưu audio: {output_path}")
    return output_path

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python gen_audio_tts.py <text> [output_path]")
        print("\nExample:")
        print("  python gen_audio_tts.py 'Xin chào' greeting.mp3")
        sys.exit(1)
    
    text = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else "output.mp3"
    
    text_to_speech(text, output_path)

