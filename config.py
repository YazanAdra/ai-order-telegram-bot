import os
from dotenv import load_dotenv

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN or not BOT_TOKEN.strip():
    raise ValueError("BOT_TOKEN is not found❗")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY or not GEMINI_API_KEY.strip():
    raise ValueError("GEMINI API KEY is not found❗")

raw_admin_id = os.getenv("ADMIN_ID")

if not raw_admin_id or not raw_admin_id.strip().isdigit():
    raise ValueError("ADMIN_ID must be a valid number in .env!")

ADMIN_ID = int(raw_admin_id.strip())

raw_orders_chat_id = os.getenv("ORDERS_CHAT_ID")

if not raw_orders_chat_id or not raw_orders_chat_id.strip():
    raise ValueError("ORDERS_CHAT_ID is not found!")

try:
    ORDERS_CHAT_ID = int(raw_orders_chat_id.strip())
except ValueError:
    raise ValueError("ORDERS_CHAT_ID must be a valid integer (e.g. -100...)!")