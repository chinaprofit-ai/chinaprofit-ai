import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to ChinaProfit AI!\n"
        "Use /calc to calculate your product profit."
    )

async def calc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        purchase, fx, shipping, price, fees = map(float, context.args)
        cost = purchase * fx + shipping
        profit = price * (1 - fees / 100) - cost

        await update.message.reply_text(
            f"Landed cost: ${cost:.2f}\n"
            f"Net profit: ${profit:.2f}"
        )
    except:
        await update.message.reply_text(
            "Example: /calc 35 0.138 2 19.99 25"
        )

def main():
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("calc", calc))
    app.run_polling()

if __name__ == "__main__":
    main()
