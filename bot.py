import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN", "8693026241:AAEpxNcYvUFvp7XeQVzd-BSNy1ZqRYAM0bk")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("""✅ Your exclusive Stake bonus is waiting!


⚡ WHAT YOU GET
200% match on your deposit — up to $500 in bonus funds


🔑 YOUR CODE
[ BONUS2026 ]


🚀 3 SIMPLE STEPS

▶ Step 1 — Click the link and register
▶ Step 2 — Deposit between $100 and $500
▶ Step 3 — Message live support to activate


⏳ Processing time: 12–24 hours

‼️ Important: Keep your deposit untouched
until the bonus is applied to your account


🔗 https://stake.com/?c=bonus2026&offer=bonus2026""")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.run_polling()
