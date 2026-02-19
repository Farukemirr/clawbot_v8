from app.core.chat_engine import respond

async def planner_agent(state):

    prompt = f"""
Sen bir Senior Software Architect'sin.

Sistem durumu:
{state}

Amaç:
- Coverage artır
- Complexity azalt
- Lint düzelt
- Riskleri minimize et

Bir PLAN üret.

JSON dön:

{{
  "objective": "...",
  "strategy": "...",
  "risk_level": "low|medium|high"
}}
"""

    response = await respond(0, prompt)
    return response
