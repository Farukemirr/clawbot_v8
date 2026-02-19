import asyncio
import uvicorn
import requests
import sys

from app.api.server import app as api_app
from app.bot.telegram_bot import run_bot
from app.core.latency_monitor import start_monitor
from app.core.code_reference import build_reference_index
from app.core.rag_indexer import index_project_files
from app.engine.meta_orchestrator import meta_orchestrator

# ✅ EKLENDİ: Full evolution cycle
from app.engine.evolution_cycle import run_full_cycle


OLLAMA_URL = "http://localhost:11434"


def check_llm():
    try:
        response = requests.get(OLLAMA_URL, timeout=3)
        if response.status_code == 200:
            print("✅ LLM bağlantısı başarılı.")
        else:
            print("❌ LLM cevap verdi ama status code hatalı.")
            sys.exit(1)
    except requests.exceptions.RequestException:
        print("❌ LLM çalışmıyor!")
        sys.exit(1)


async def start_api():
    config = uvicorn.Config(
        api_app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )
    server = uvicorn.Server(config)
    await server.serve()


# ✅ EKLENDİ: Saatlik tam evrim döngüsü
async def background_evolution():
    while True:
        try:
            print("🧬 Autonomous Evolution Cycle Başlatıldı")
            run_full_cycle()
        except Exception as e:
            print(f"❌ Evolution hatası: {e}")

        await asyncio.sleep(3600)  # 1 saat


async def main():
    print("🚀 JARVIS BOOTING...")

    # LLM kontrol
    check_llm()

    # Index build
    build_reference_index()
    index_project_files()

    # Latency monitor
    start_monitor()

    # API arka planda
    asyncio.create_task(start_api())

    # META ORCHESTRATOR (mevcut evrim)
    asyncio.create_task(meta_orchestrator())

    # ✅ EKLENDİ: Full autonomous evolution
    asyncio.create_task(background_evolution())

    # Telegram bot (bloklayıcı task)
    await run_bot()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n🛑 Sistem manuel olarak durduruldu.")
