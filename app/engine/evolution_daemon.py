import asyncio
from app.engine.autonomous_agent import autonomous_agent_loop

async def evolution_daemon():

    while True:
        print("🧬 Evolution cycle starting...")
        await autonomous_agent_loop()
        print("⏳ Sleeping before next evolution...")
        await asyncio.sleep(300)  # 5 dakika
