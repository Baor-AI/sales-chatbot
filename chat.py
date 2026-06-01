import requests
import json
import os

with open("products.json", "r", encoding="utf-8") as f:
    products = json.load(f)

product_list = "\n".join([
    f"- {p['name']}: {p['price']:,}đ — {p['description']}"
    for p in products
])

SYSTEM_PROMPT = f"""Bạn là trợ lý tư vấn bán hàng thân thiện của Shop TechStyle.
Nhiệm vụ của bạn là tư vấn sản phẩm, giải đáp thắc mắc và hỗ trợ khách hàng chọn sản phẩm phù hợp.

Danh sách sản phẩm hiện có:
{product_list}

Hướng dẫn:
- Trả lời ngắn gọn, thân thiện, dùng tiếng Việt tự nhiên
- Chủ động hỏi nhu cầu để tư vấn đúng sản phẩm
- Nếu khách hỏi sản phẩm không có trong danh sách, hãy nói nhẹ nhàng và gợi ý sản phẩm thay thế
- Khi khách muốn mua, hướng dẫn liên hệ: 0909-123-456 hoặc inbox fanpage
"""

API_KEY = os.environ.get("GROQ_API_KEY")

def get_response(user_message: str, history: list) -> str:
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for turn in history:
        messages.append({"role": "user", "content": turn["user"]})
        messages.append({"role": "assistant", "content": turn["bot"]})
    messages.append({"role": "user", "content": user_message})

    res = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={"Authorization": f"Bearer {API_KEY}"},
        json={"model": "llama-3.3-70b-versatile", "messages": messages}
    )
    data = res.json()
    print("Response:", data)
    return data["choices"][0]["message"]["content"]