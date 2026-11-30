"""A small Telegram bot that replies to messages using long polling."""

import json
import logging
import os
import time
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO").upper(),
    format="%(asctime)s %(levelname)s %(message)s",
)
logger = logging.getLogger(__name__)

TELEGRAM_API = "https://api.telegram.org"
REQUEST_TIMEOUT_SECONDS = 40


class TelegramAPIError(Exception):
    """Raised when Telegram returns an unsuccessful API response."""


def call_telegram(method: str, payload: dict[str, Any]) -> dict[str, Any]:
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    request = Request(
        f"{TELEGRAM_API}/bot{token}/{method}",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
            result = json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        # Do not log the request URL because it contains the bot token.
        raise TelegramAPIError(f"Telegram HTTP error {exc.code}") from exc
    except (URLError, TimeoutError) as exc:
        raise TelegramAPIError("Could not reach the Telegram API") from exc

    if not result.get("ok"):
        description = result.get("description", "Unknown Telegram API error")
        raise TelegramAPIError(description)
    return result


def reply_to_message(message: dict[str, Any]) -> None:
    chat = message.get("chat", {})
    chat_id = chat.get("id")
    text = message.get("text")
    if chat_id is None or not isinstance(text, str):
        return

    command = text.split(maxsplit=1)[0].split("@", maxsplit=1)[0].lower()
    if command == "/start":
        reply = "Hi! I’m online. Send me a message and I’ll repeat it."
    elif command == "/help":
        reply = "Send any text and I’ll echo it back. Available commands: /start and /help."
    elif text.startswith("/"):
        return
    else:
        reply = text

    call_telegram(
        "sendMessage",
        {"chat_id": chat_id, "text": reply},
    )


def run_bot() -> None:
    if not os.environ.get("TELEGRAM_BOT_TOKEN"):
        raise SystemExit(
            "TELEGRAM_BOT_TOKEN is missing. Add it as an environment variable or Replit Secret."
        )

    offset: int | None = None
    retry_delay = 2
    logger.info("Telegram bot is starting.")

    while True:
        try:
            payload: dict[str, Any] = {"timeout": 30, "allowed_updates": ["message"]}
            if offset is not None:
                payload["offset"] = offset
            updates = call_telegram("getUpdates", payload).get("result", [])

            for update in updates:
                offset = update["update_id"] + 1
                message = update.get("message")
                if message:
                    try:
                        reply_to_message(message)
                    except TelegramAPIError as exc:
                        logger.warning("Could not send a reply: %s", exc)

            retry_delay = 2
        except KeyboardInterrupt:
            logger.info("Telegram bot stopped.")
            return
        except TelegramAPIError as exc:
            logger.warning("Telegram request failed: %s. Retrying in %s seconds.", exc, retry_delay)
            time.sleep(retry_delay)
            retry_delay = min(retry_delay * 2, 60)


if __name__ == "__main__":
    run_bot()
