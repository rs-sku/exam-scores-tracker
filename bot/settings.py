import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    BOT_TOKEN = os.getenv("BOT_TOKEN")
    API_HOST = os.getenv("API_HOST")
    API_PORT = int(os.getenv("API_PORT", 8000))
    API_BASE_URL = f"http://{API_HOST}:{API_PORT}/api/v1"
