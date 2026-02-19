import httpx
import os
from app.core.state import State
from app.core.canary import CanaryManager
from app.api.metrics import average_latency

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

MODEL_NAME = "llama-3.1-8b-instant"   # hızlı ve güçlü

memory = {}
MAX_MEMORY = 10


async def respond(user_id: int, message: str) -> str:
    if user_id not in memory:
        memory[user_id] = []

    memory[user_id].append(message)
    memory[user_id] = memory[user_id][-MAX_MEMORY:]

    system_context = f"""
Sistem Bilgisi:
- Versiyon: {State.version}
- Canary Oranı: {CanaryManager.get_ratio()}%
- Ortalama Latency: {average_latency():.2f}s
"""

    messages = [
        {"role": "system", "content": "Sen Jarvis V8 AI'sin. Teknik ve mantıklı cevap ver."},
        {"role": "system", "content": system_context},
    ]

    for msg in memory[user_id]:
        messages.append({"role": "user", "content": msg})

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "temperature": 0.7
    }

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(GROQ_URL, json=payload, headers=headers)

        if response.status_code != 200:
            return f"⚠️ Groq hata kodu: {response.status_code} - {response.text}"

        result = response.json()
        answer = result["choices"][0]["message"]["content"]

        memory[user_id].append(answer)
        memory[user_id] = memory[user_id][-MAX_MEMORY:]

        return answer.strip()

    except Exception as e:
        return f"⚠️ Groq bağlantı hatası: {str(e)}"
