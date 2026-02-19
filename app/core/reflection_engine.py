from app.core.chat_engine import respond


async def reflect_on_patch(summary):
    prompt = f"""
Aşağıdaki sistem değişikliğini değerlendir.

Risk var mı?
Daha iyi çözüm var mı?
Gerçekten iyileşme oldu mu?

{summary}
"""
    return await respond(0, prompt)
