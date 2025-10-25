mkdir vtv-app-game
cd vtv-app-game

python3.10 -m venv venv
source venv/bin/activate

pip install google-genai python-dotenv

npm i -g vercel
vercel login

mkdir images
add images

create .env
GOOGLE_API_KEY=""


************create gen_game.py:**************

import os
import textwrap
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")
if not API_KEY:
    raise SystemExit("Vui lòng đặt GOOGLE_API_KEY trong .env")

client = genai.Client(api_key=API_KEY)

ROOT_DIR = "/home/team_cv/ntvinh/vtv-app-game"
IMAGE_FOLDER = os.path.join(ROOT_DIR, "images")
OUT_DIR = os.path.join(ROOT_DIR, "app")
os.makedirs(OUT_DIR, exist_ok=True)

image_files = []
for fn in sorted(os.listdir(IMAGE_FOLDER)):
    if fn.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
        path = os.path.join(IMAGE_FOLDER, fn)
        print("Uploading", path)
        uploaded = client.files.upload(file=path)
        image_files.append((fn, uploaded))

if not image_files:
    raise SystemExit("Không tìm thấy ảnh trong folder 'images'")


image_list_text = "\n".join(f"- {fname}" for fname, _ in image_files)
prompt = textwrap.dedent(f"""
You are an expert game developer and web engineer.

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

Return only the final HTML file.
""")

contents = [prompt] + [uf for _, uf in image_files]

print("Requesting Gemini to generate index.html ...")
resp = client.models.generate_content(
    model="gemini-2.5-pro",
    contents=contents
)

html_text = resp.text or ""
if not html_text.strip():
    raise SystemExit("Gemini trả về rỗng — kiểm tra logs / API key / quota")

out_path = os.path.join(OUT_DIR, "index.html")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(html_text)

print("Bạn có thể mở file này bằng trình duyệt để chơi locally.")

************create gen_game.py:**************



vercel deploy --prod app