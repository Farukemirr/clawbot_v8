from app.core.chat_engine import respond

async def coder_agent(plan, project_summary):

    prompt = f"""
Plan:
{plan}

Sistem özeti:
{project_summary}

SADECE unified diff üret.
Açıklama yazma.
"""

    return await respond(0, prompt)
