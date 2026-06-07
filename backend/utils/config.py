from dotenv import load_dotenv
import os

load_dotenv()

API_URL = os.getenv("API_URL")

DATABASE_URL = os.getenv("DATABASE_URL")

SECRET_KEY = os.getenv("SECRET_KEY")