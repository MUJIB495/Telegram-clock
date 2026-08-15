import os
import asyncio
from datetime import datetime
from zoneinfo import ZoneInfo
from telethon import TelegramClient, functions

api_id = int(os.environ["API_ID"])
api_hash = os.environ["API_HASH"]

BASE_NAME = "𝙉𝙊𝙀𝙓𝙏𝙍𝘼 🐉"
TZ = ZoneInfo("Asia/Tehran")

client = TelegramClient("session", api_id, api_hash)

def fancy_digits(text):
    return text.translate(str.maketrans(
        "0123456789",
        "𝟎𝟏𝟐𝟑𝟒𝟓𝟔𝟕𝟖𝟗"
    ))

async def main():
    await client.start()

    last_minute = None

    while True:
        now = datetime.now(TZ)
        minute = now.strftime("%Y-%m-%d %H:%M")

        if minute != last_minute:
            clock = fancy_digits(now.strftime("%H:%M"))
            await client(functions.account.UpdateProfileRequest(
                first_name=f"{BASE_NAME} • {clock}"
            ))
            last_minute = minute
            print(f"Updated: {clock}")

        await asyncio.sleep(1)

with client:
    client.loop.run_until_complete(main())
