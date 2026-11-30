# Running the Telegram echo bot

- The Replit run command is `python 'bot[1].py'`.
- Add `TELEGRAM_BOT_TOKEN` as a Replit Secret before starting the bot.
- The echo bot uses Python's standard library and needs no package installation.
- It uses Telegram long polling; do not run multiple copies with the same token.

For Render, use the `render.yaml` Blueprint to create a Background Worker. Add
`TELEGRAM_BOT_TOKEN` when prompted in Render. The Blueprint uses the smallest
listed worker plan, currently $7/month. Stop the Replit workflow before the
Render worker starts so both processes do not poll the same token.

`bot.py` is a separate shop bot. Its required `digital_perks` package is not
present in this import, so the configured run command intentionally uses the
echo bot instead.
