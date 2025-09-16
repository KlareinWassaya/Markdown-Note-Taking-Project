import os

from dotenv import load_dotenv

from src.config.definitions import ENV_PATH

load_dotenv(ENV_PATH)

# Fast API server settings
SERVER_HOST = os.getenv("SERVER_HOST")
SERVER_PORT = os.getenv("SERVER_PORT")
SERVER_USE_RELOADER = os.getenv("SERVER_USE_RELOADER", "false").casefold() == "true"

# Database settings
DB_DATABASE = os.getenv("DB_DATABASE")
DB_USERNAME = os.getenv("DB_USERNAME")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = int(os.getenv("DB_PORT", 5432))
DB_URL = (
    os.getenv("DB_URL")
    or f"postgresql+psycopg2://{DB_USERNAME}:{DB_PASSWORD}@{DB_HOST}/{DB_DATABASE}"
)

# Auth settings
SECRET_KEY = str(os.getenv("SECRET_KEY"))
ALGORITHM = str(os.getenv("ALGORITHM"))
ACCESS_TOKEN_MINUTES = int(os.getenv("ACCESS_TOKEN_MINUTES", 1))
REFRESH_TOKEN_DAYS = int(os.getenv("REFRESH_TOKEN_DAYS", 1))
REACTIVATION_TOKEN_MINUTES = int(os.getenv("REACTIVATION_TOKEN_MINUTES", 5))

# External APIs
LANGUAGE_TOOL_URL = os.getenv("LANGUAGE_TOOL_URL")
API_URL = os.getenv("API_URL")
API_KEY = os.getenv("API_KEY")
API_MODEL = os.getenv("API_MODEL")

# MailTrap Settings
MAILTRAP_HOST = os.getenv("MAILTRAP_HOST")
MAILTRAP_PORT = os.getenv("MAILTRAP_PORT")
MAILTRAP_USER = os.getenv("MAILTRAP_USER")
MAILTRAP_PASS = os.getenv("MAILTRAP_PASS")

# Dropbox Settings
DROPBOX_TOKEN = os.getenv("DROPBOX_TOKEN")
DROPBOX_UPLOAD_URL = os.getenv("DROPBOX_UPLOAD_URL")
