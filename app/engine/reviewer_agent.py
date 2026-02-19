from app.core.chat_engine import respond

async def reviewer_agent(plan, patch_result, quality):

    prompt = f"""
Plan:
{plan}

Patch sonucu:
{patch_result}

Quality:
{quality}

Risk analizi yap.

JSON dön:

{{
  "decision": "approve|reject",
  "reason": "...",
  "confidence": 0-100
}}
"""

    return await respond(0, prompt)
