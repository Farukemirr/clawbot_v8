from app.core.chat_engine import respond

async def strategy_agent(quality):

    prompt = f"""
Kalite durumu:
{quality}

3 farklı geliştirme stratejisi üret.
Her biri farklı yaklaşım kullansın.

JSON liste dön:
[
  {{"strategy": "...", "risk": "..."}},
  {{"strategy": "...", "risk": "..."}},
  {{"strategy": "...", "risk": "..."}}
]
"""

    return await respond(0, prompt)
