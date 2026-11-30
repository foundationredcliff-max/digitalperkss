# DigitalPerks Telegram Bots

This imported project contains two bot scripts:

- `bot[1].py` is a standalone Telegram echo bot. Replit is configured to run
  this bot. Add `TELEGRAM_BOT_TOKEN` in Replit Secrets before starting it.
- `bot.py` is the shop bot, but its required `digital_perks` package is not
  included in this import, so it cannot run yet.

See [README[1].md](README%5B1%5D.md) for the echo bot setup details.

## Deploy the echo bot on Render

This bot uses Telegram long polling, so deploy it as a Render **Background
Worker**, not a web service. The included `render.yaml` defines the worker and
asks for `TELEGRAM_BOT_TOKEN` in Render without storing the token in the
repository.

1. Push this repository to GitHub.
2. In Render, create a Blueprint and select the repository.
3. Enter the bot token when Render prompts for `TELEGRAM_BOT_TOKEN`, then deploy.
4. Check the worker logs for `Telegram bot is starting.` and message the bot
   with `/start`.

The configured worker plan is `0.5c-512mb` (currently listed at $7/month).
Render charges only after you create the worker. Stop the Replit
`Run Telegram Echo Bot` workflow before the Render worker starts; only one
instance can poll a bot token at a time.

The shop bot in `bot.py` still cannot run because this import does not include
its `digital_perks` package.