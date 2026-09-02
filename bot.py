import os
import json
import threading
import urllib.request
from datetime import datetime, timezone
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN", "8693026241:AAEnXtKEhgtASsFuy8XCYlPWORddO5PVk_g")

# Лист юзеров, нажавших /start, пишется в Google-таблицу через Apps Script webhook.
# URL задаётся в переменной окружения SHEETS_WEBHOOK_URL (см. LOGGING_SETUP.md).
# Если переменная не задана — логирование просто выключено, бот работает как раньше.
SHEETS_WEBHOOK_URL = os.environ.get("SHEETS_WEBHOOK_URL")
BRAND = "Stake 200% (GEM)"


def log_start(user):
    """Дописывает строку про юзера в Google-таблицу.
    Работает в фоновом потоке: не блокирует бота и не падает при ошибке."""
    if not SHEETS_WEBHOOK_URL:
        return
    payload = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "brand": BRAND,
        "user_id": getattr(user, "id", ""),
        "username": getattr(user, "username", "") or "",
        "first_name": getattr(user, "first_name", "") or "",
        "last_name": getattr(user, "last_name", "") or "",
        "language_code": getattr(user, "language_code", "") or "",
        "is_premium": getattr(user, "is_premium", "") or "",
    }

    def _send():
        try:
            data = json.dumps(payload).encode("utf-8")
            req = urllib.request.Request(
                SHEETS_WEBHOOK_URL,
                data=data,
                headers={"Content-Type": "application/json"},
            )
            urllib.request.urlopen(req, timeout=10)
        except Exception as e:
            print(f"[log_start] не удалось записать юзера: {e}")

    threading.Thread(target=_send, daemon=True).start()


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    log_start(update.effective_user)
    await update.message.reply_text("""✅ Your exclusive Stake bonus is waiting!


⚡ WHAT YOU GET
200% match on your deposit — up to $500 in bonus funds


🔑 YOUR CODE
[ GEM ]


🚀 3 SIMPLE STEPS

▶ Step 1 — Click the link and register
▶ Step 2 — Deposit between $100 and $500
▶ Step 3 — Message live support to activate


⏳ Processing time: 12–24 hours

‼️ Important: Keep your deposit untouched
until the bonus is applied to your account


🔗 https://stake.com/?c=gem&offer=gem""")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.run_polling()
