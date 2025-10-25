#!/usr/bin/env python3
from openai import OpenAI

# --- Cấu hình ---  
# Thay <your_api_key> bằng API key của bạn
client = OpenAI(
  api_key="sk-P-_CCMOZXapmlTxBSZVW5g",
  base_url="https://api.thucchien.ai"
)

response = client.chat.completions.create(
  model="gemini-2.5-pro", # Chọn model bạn muốn
  messages=[
      {
          "role": "user",
          "content": "Explain the concept of API gateway in simple terms."
      }
  ]
)

print(response.choices[0].message.content)
