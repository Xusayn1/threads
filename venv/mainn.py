from telethon import TelegramClient
from telethon.sessions import StringSession
api_id = 38292046
api_hash = 'df36e5964a3dc3068709bde93cec1e4e'
client = TelegramClient('scout21', api_id, api_hash)
async def main():
    await client.start()
with client:
    client.loop.run_until_complete(main())
print("Сессия успешно создана/авторизована!")
