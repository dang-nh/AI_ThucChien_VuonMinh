import os
import base64
import sys
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


def encode_image(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def generate_game_html(
    image_folder="images",
    output_path="app/index.html",
    model="gemini-2.5-flash"
):
    if not os.path.exists(image_folder):
        print(f"❌ Không tìm thấy folder: {image_folder}")
        return None

    client = OpenAI(
        api_key=os.getenv("THUCCHIEN_API_KEY"),
        base_url=os.getenv("THUCCHIEN_BASE_URL")
    )

    image_files = []
    for fn in sorted(os.listdir(image_folder)):
        if fn.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
            path = os.path.join(image_folder, fn)
            image_files.append((fn, path))

    if not image_files:
        print(f"❌ Không tìm thấy ảnh trong folder '{image_folder}'")
        return None

    print(f"🎮 Đang tạo game HTML từ {len(image_files)} hình ảnh...")

    image_list_text = "\n".join(f"- {fname}" for fname, _ in image_files)
    prompt_text = f"""You are an expert game developer and web engineer.

TASK:
Generate a complete, playable web game (single-file HTML with inline CSS and JS) inspired by the following images:
{image_list_text}

CONSTRAINTS:
- OUTPUT: Only the full content of one file named index.html (a full HTML document).
- Must be fully self-contained (no external CDN or framework).
- The gameplay must run smoothly in any modern browser.
- Use **optimized Canvas rendering** (requestAnimationFrame, no heavy DOM updates).
- Game should include basic interactions (keyboard or mouse) and a clear win/lose condition.
- Include a small start screen and replay option.
- Avoid overcomplicated physics or animations — prioritize **smooth FPS (≥ 60)**.
- Code must be **structured cleanly**, using functions or simple ES6 classes.
- Do NOT include explanations, markdown, or code fences.
- Use the provided images only as inspiration for the theme (e.g., color, atmosphere), not as assets to load.

EXAMPLES OF GOOD GAME TYPES:
- simple runner (jump obstacles),
- catch falling objects,
- aim & click targets,
- puzzle match or tile flip.

Return only the final HTML file."""

    content_parts = [{"type": "text", "text": prompt_text}]

    for fname, fpath in image_files:
        print(f"📎 Đang encode: {fname}")
        base64_image = encode_image(fpath)
        content_parts.append({
            "type": "image_url",
            "image_url": {
                "url": f"data:image/jpeg;base64,{base64_image}"
            }
        })

    print(f"🤖 Đang gọi API với model {model}...")

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": content_parts
            }
        ],
        max_tokens=16000
    )

    html_text = response.choices[0].message.content

    if not html_text or not html_text.strip():
        print("❌ API trả về rỗng")
        return None

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_text)

    print(f"✅ Đã lưu game: {output_path}")
    print(f"🌐 Mở file bằng trình duyệt để chơi!")
    return output_path


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python gen_app_game.py <image_folder> [output_path]")
        print("\nExample:")
        print("  python gen_app_game.py images")
        print("  python gen_app_game.py images game/index.html")
        sys.exit(1)

    image_folder = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else "app/index.html"

    generate_game_html(image_folder, output_path)