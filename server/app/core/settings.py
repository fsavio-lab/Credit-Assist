from dotenv import load_dotenv
import os

load_dotenv()


class Settings:
    ACCESS_TOKEN_EXPIRE_MINUTES = 30  # 30 minutes
    REFRESH_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7  # 7 days
    MONGO_URI = os.getenv("MONGO_URI", "mongodb://127.0.0.1:27017")
    MONGO_DB = "credit_assist"
    JWT_ALGORITHM = "HS256"
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "")  # should be kept secret
    JWT_REFRESH_SECRET_KEY = os.getenv("JWT_REFRESH_SECRET_KEY", "")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "DEBUG")
    ALLOWED_HOSTS = os.getenv("ALLOWED_HOSTS","*").split(",")
    EXCLUDED_ROUTES = ["/health", "/docs", "/openapi.json"]



SETTINGS = Settings()
