print("Starting the bot...")

import random
import time
from telethon import TelegramClient, events

# ✅ Your Telegram API credentials
API_ID = "24136159"  # Replace with your API ID
API_HASH = "5578d3e66b8e3f32c838c8e1eddaeb81"  # Replace with your API Hash

# ✅ Create a session for your Telegram account
client = TelegramClient("telegram_bot", API_ID, API_HASH)

# ✅ Define project-specific keywords and responses
query_responses = {
    "how to transfer funds?": "To transfer funds, open your wallet, select 'Send', and enter the recipient's address.",
    "what is trust wallet?": "Trust Wallet is a secure mobile wallet that allows you to manage your crypto assets.",
    "how to buy crypto?": "To buy crypto, you can use your Trust Wallet through a third-party exchange.",
    "how to restore my wallet?": "To restore your wallet, open Trust Wallet, select 'Settings', then 'Wallets', and click 'Restore Wallet'.",
    "what is a private key?": "A private key is a secret number used to authorize transactions on your wallet. Keep it safe!",
    "how to create a new wallet?": "To create a new wallet, open Trust Wallet, go to 'Settings', and select 'Create New Wallet'.",
    "how to use dApps in Trust Wallet?": "You can access decentralized applications (dApps) from the 'Browser' tab in your Trust Wallet.",
    "how to swap tokens in Trust Wallet?": "To swap tokens, open Trust Wallet, go to 'DEX', select the token pair, and proceed with the swap.",
    "what is staking?": "Staking involves locking up your crypto to help secure a blockchain network and earn rewards over time.",
    "how to buy NFTs?": "To buy NFTs, use the 'DApp' browser in Trust Wallet to access marketplaces like OpenSea, then purchase the NFT you like.",
    "hello": "Hello! How can I assist you today?",
    "hi": "Hi there! How can I help you?",
    "good morning": "Good morning! How can I assist you today?",
    "good evening": "Good evening! Let me know how I can help you.",
    "thank you": "You're welcome! I'm happy to help.",
    "thanks": "No problem! If you need anything else, feel free to ask.",
    "welcome": "Welcome! I'm here to assist you with any questions you have."
}

# ✅ Simulate human-like variation
def add_human_variation(response):
    variations = [
        response,
        f"{response} 😊",
        f"Hmm... {response}",
        f"Interesting! {response}"
    ]
    return random.choice(variations)

# ✅ Check for query keywords
def get_reply(user_message):
    for keyword, response in query_responses.items():
        if keyword in user_message.lower():
            return add_human_variation(response)
    return None

# ✅ Handle incoming messages
@client.on(events.NewMessage(incoming=True))
async def auto_reply(event):
    sender = await event.get_sender()

    # ✅ Ignore messages from yourself
    if sender.is_self:
        return

    user_message = event.message.message.strip()
    print(f"📨 Received: {user_message}")

    # ✅ Check for relevant queries
    bot_reply = get_reply(user_message)

    # ✅ If a valid response is found, reply
    if bot_reply:
        delay = random.uniform(2, 5)
        time.sleep(delay)
        await event.reply(bot_reply)

# ✅ Start the bot
async def main():
    await client.start()
    print("✅ Basic Query-Response Bot Running...")
    await client.run_until_disconnected()

with client:
    client.loop.run_until_complete(main())
