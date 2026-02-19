import json
import httpx
import os
import re

from app.core.chat_engine import respond
from app.core.tool_registry import execute_tool
from app.core.autonomous_engineer import autonomous_improve_cycle

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = "llama-3.1-8b-instant"

MAX_STEPS = 3


def extract_github_link(text: str):
    match = re.search(r"https://github\.com/[^\s]+", text)
    return match.group(0) if match else None


async def autonomous_decision(user_id: int, message: str) -> str:

    # 🔧 Engineer Mode Trigger
    if "improve" in message.lower() or "refactor" in message.lower():
        return await autonomous_improve_cycle()

    # 🔍 GitHub Link Direkt Analiz
    github_link = extract_github_link(message)
    if github_link:
        tool_output = execute_tool("github_analyze", github_link)
        return await respond(
            user_id,
            f"Aşağıdaki GitHub projesini teknik olarak analiz et:\n{tool_output}"
        )

    context = message
    step = 0

    while step < MAX_STEPS:

        planning_prompt = f"""
Sen bir otonom agentsin.

Kullanıcı mesajı:
{context}

Sadece JSON üret:

{{
  "action": "chat" | "tool" | "final",
  "tool_name": "python_version | memory_usage",
  "tool_input": ""
}}

Sadece JSON üret.
"""

        payload = {
            "model": MODEL_NAME,
            "messages": [
                {"role": "system", "content": "Sadece JSON üret."},
                {"role": "user", "content": planning_prompt}
            ],
            "temperature": 0
        }

        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        }

        try:
            async with httpx.AsyncClient(timeout=20.0) as client:
                response = await client.post(GROQ_URL, json=payload, headers=headers)

            result = response.json()
            plan_raw = result["choices"][0]["message"]["content"]
            plan = json.loads(plan_raw)

        except Exception:
            return await respond(user_id, message)

        action = plan.get("action")

        if action == "tool":
            tool_name = plan.get("tool_name")
            tool_input = plan.get("tool_input", "")
            tool_output = execute_tool(tool_name, tool_input)

            context = f"""
Kullanıcı isteği:
{message}

Tool çıktısı:
{tool_output}

Sonuca göre devam et.
"""
            step += 1
            continue

        if action == "final":
            return await respond(user_id, context)

        if action == "chat":
            return await respond(user_id, message)

        return await respond(user_id, message)

    return "⚠️ Maksimum adım sayısına ulaşıldı."
