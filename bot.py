"""Starter Telegram bot for ChinaProfit AI.
Set TELEGRAM_BOT_TOKEN in your environment before running.
This is a basic MVP calculator; exchange rates are entered by the user.
"""
import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(level=logging.INFO)
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to ChinaProfit AI!\n"
        "Estimate your landed cost and profit.\n"
        "Use /calc purchase_cny purchase_fx shipping_cny shipping_fx customs_usd other_usd sell_price_usd fees_percent\n"
        "Example: /calc 35 0.138 8 0.138 0.5 0.3 19.99 25"
    )

async def calc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        if len(context.args) != 8:
            raise ValueError("Please provide exactly 8 values.")
        purchase, purchase_fx, shipping, shipping_fx, customs, other, price, fees = map(float, context.args)
        landed = purchase * purchase_fx + shipping * shipping_fx + customs + other
        profit = price * (1 - fees / 100) - landed
        margin = (profit / price * 100) if price else 0
        await update.message.reply_text(
            f"Landed cost: ${landed:.2f}\n"
            f"Estimated profit/unit: ${profit:.2f}\n"
            f"Net margin: {margin:.1f}%\n"
            "Estimate only — verify all costs and rates."
        )
    except (ValueError, TypeError):
        await update.message.reply_text("Format: /calc 35 0.138 8 0.138 0.5 0.3 19.99 25")

def main():
    if not TOKEN:
        raise RuntimeError("Set TELEGRAM_BOT_TOKEN first.")
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("calc", calc))
    app.run_polling()

if __name__ == "__main__":
    main()
