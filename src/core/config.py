import os

from dotenv import load_dotenv


class Settings:
    def __init__(self):
        load_dotenv()
        self.DATABASE_URL = os.getenv("DATABASE_URL")

env_settings = Settings()
