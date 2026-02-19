import asyncio
from app.core.autonomous_engineer import autonomous_improve_cycle

IMPROVE_INTERVAL = 900  # 15 dakika


async def continuous_improvement_loop():
    while True:
        try:
            result = await autonomous_improve_cycle()
            print(f"[ENGINEER LOOP] {result}")
        except Exception as e:
            print(f"[ENGINEER ERROR] {e}")

        await asyncio.sleep(IMPROVE_INTERVAL)
