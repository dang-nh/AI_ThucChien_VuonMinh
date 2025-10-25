curl https://api.thucchien.ai/chat/completions \
-H "Content-Type: application/json" \
-H "Authorization: Bearer sk-T_2-s6z0Z8bBLQm-_QLyeg" \
-d '{
  "model": "gemini-2.5-flash",
  "messages": [
    {
      "role": "system",
      "content": "Bạn là một trợ lý ảo"
    },
    {
      "role": "user",
      "content": "Hãy viết một câu giới thiệu về Việt Nam."
    }
  ]
}'