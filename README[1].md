# Telegram Echo Bot

A small Telegram bot starter. It responds to `/start` and `/help`, and repeats
regular text messages. It uses Python's standard library, so no packages need
to be installed.

## 1. Create a Telegram bot

1. Open Telegram and start a chat with `@BotFather`.
2. Send `/newbot` and follow the prompts.
3. Copy the token BotFather gives you. Treat it like a password.

## 2. Run it locally

Use Python 3.10 or newer. Set the token as an environment variable, then run:

```bash
export TELEGRAM_BOT_TOKEN="your-token-from-BotFather"
python bot.py
```

On Windows PowerShell:

```powershell
$env:TELEGRAM_BOT_TOKEN = "your-token-from-BotFather"
python bot.py
```

Keep the terminal open while you want the bot running. Do not put your real
token in `bot.py`, `README.md`, or a committed `.env` file.

## 3. Upload to GitHub

Create a new empty GitHub repository, then upload these project files:

- `bot.py`
- `requirements.txt`
- `.env.example`
- `.gitignore`
- `README.md`
- `.replit`

The `.gitignore` excludes `.env` so a local token file is not accidentally
uploaded. If a real token is ever committed, revoke it with `@BotFather` and
create a new one.

## 4. Run it on Replit

1. Import the GitHub repository into Replit.
2. Open **Secrets** and add `TELEGRAM_BOT_TOKEN` with the token from BotFather.
3. Run the app. Check the console for `Telegram bot is starting.`
4. Message your bot in Telegram and send `/start`.

To keep the bot running continuously after publishing, use a **Reserved VM**
deployment. The included `.replit` file sets the production command to
`python bot.py`.

## Notes

- This starter uses Telegram long polling; it does not need a public webhook URL.
- Only one running copy should poll this bot token at a time.
- The bot replies to text messages in chats where it has been started.
