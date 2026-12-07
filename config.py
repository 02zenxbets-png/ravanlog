import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "8972719264:AAHSVAoum9vecfpBCJdOGKUm1dGHARELrXA")
MONGODB_URL = os.getenv("MONGODB_URL", "mongodb+srv://knight_rider:GODGURU12345@knight.jm59gu9.mongodb.net/?retryWrites=true&w=majority")
ADMIN_IDS = list(
    map(int, filter(None, os.getenv("ADMIN_IDS", "305945862,7859465908").split(",")))
)
LOG_CHANNEL_ID = int(os.getenv("LOG_CHANNEL_ID", "-1003921554779"))
PORT = int(os.getenv("PORT", 8000))

# Pyrogram user session (for pending request approval)
API_ID = int(os.getenv("API_ID", "22746239"))
API_HASH = os.getenv("API_HASH", "a98ec8cfd8572a3a7c936cf828fe6215")
