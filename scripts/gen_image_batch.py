import os
import requests
import time
from openai import OpenAI
from dotenv import load_dotenv
from tqdm import tqdm
import yaml

load_dotenv()

def generate_images_batch(prompts_dict, output_dir="outputs", delay=2):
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
            time.sleep(delay)
            
        except Exception as e:
            print(f"\n❌ Lỗi với {name}: {e}")
            results[name] = None
    
    return results

if __name__ == "__main__":
    prompts = {
        "scene1": "Vietnamese girl, 12 years old, black hair in ponytail, blue school uniform, smiling, anime style, white background",
        "scene2": "Vietnamese elderly man, 70 years old, gray hair, glasses, traditional ao dai, wise expression, anime style",
        "scene3": "Hanoi street with red flags, morning sunlight, warm atmosphere, detailed background, anime style",
        "scene4": "Vietnamese family home interior, wooden furniture, ancestor altar, cozy atmosphere, anime style",
        "scene5": "Ba Dinh Square, Ho Chi Minh Mausoleum, crowds of people, patriotic scene, realistic style"
    }
    
    print(f"🎨 Đang tạo {len(prompts)} hình ảnh...\n")
    results = generate_images_batch(prompts, output_dir="batch_outputs")
    
    success_count = len([r for r in results.values() if r])
    print(f"\n✅ Hoàn thành! Đã tạo {success_count}/{len(prompts)} ảnh")
    
    print("\n📁 Kết quả:")
    for name, path in results.items():
        status = "✅" if path else "❌"
        print(f"  {status} {name}: {path if path else 'Failed'}")

