from app.core.chat_engine import respond


async def planner_agent(message):
    return await respond(0, f"Stratejik plan üret:\n{message}")


async def engineer_agent(context):
    return await respond(0, f"Bu sistemi iyileştir:\n{context}")


async def reviewer_agent(context):
    return await respond(0, f"Bu değişikliği teknik olarak değerlendir:\n{context}")
