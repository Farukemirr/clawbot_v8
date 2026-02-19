import asyncio
import logging
import time
from collections import defaultdict, deque
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

from app.config import BOT_TOKEN
from app.bot.command_router import route_intent
from app.bot.nlp_intent_parser import parse_intent

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# --- simple global rate limit (dakikada 30 istek)
REQUESTS = deque(maxlen=30)

def can_call():
    now = time.time()
    REQUESTS.append(now)
    if len(REQUESTS) < 30:
        return True
    return now - REQUESTS[0] > 60

# --- user cooldown (aynı mesaj 10 sn içinde işlenmez)
USER_CACHE = defaultdict(lambda: ("", 0))
COOLDOWN = 10


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not can_call():
        await update.message.reply_text("⛔ Sistem yoğun. 1 dk sonra tekrar deneyin.")
        return

    user_id = update.effective_user.id
    text = (update.message.text or "").strip()
    last_text, last_time = USER_CACHE[user_id]

    if text == last_text and time.time() - last_time < COOLDOWN:
        return

    USER_CACHE[user_id] = (text, time.time())

    intent = parse_intent(text)
    result = await route_intent(intent, text)

    await update.message.reply_text(result[:4000])


async def cmd_status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    result = await route_intent("SYSTEM_STATUS", "")
    await update.message.reply_text(result)


async def run_bot():
    app = (
        ApplicationBuilder()
        .token(BOT_TOKEN)
        .connect_timeout(30)
        .read_timeout(30)
        .build()
    )

    app.add_handler(CommandHandler("status", cmd_status))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    logger.info("🤖 Autonomous Engineer aktif.")

    # ✅ DOĞRU INDENT
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
