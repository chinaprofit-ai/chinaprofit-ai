# ChinaProfit AI — MVP v0.3

A starter MVP for global sellers sourcing products from China.

## Included
- `web/index.html`: responsive landed-cost and profit calculator, scenario history (browser localStorage), CSV export.
- `supabase/schema.sql`: starter Supabase/Postgres tables and row-level security policies.
- `telegram-bot/`: starter Telegram bot with `/start` and `/calc`.

## Run the website locally
Open `web/index.html` in a browser. The calculator works locally and does not upload data.

## Telegram bot setup
1. Create a bot with Telegram's BotFather and copy its token.
2. In `telegram-bot`, install dependencies: `pip install -r requirements.txt`.
3. Set `TELEGRAM_BOT_TOKEN` in your environment.
4. Run `python bot.py`.

## Important limitations
This is a prototype, not a deployed production service. It has no live FX feed, login, cloud sync, AI API, payments, or connection between the website and Telegram bot. The Supabase schema is a starter only; configure and test policies before storing real customer data.
