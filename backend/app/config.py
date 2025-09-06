import os

class Settings:
    PROJECT_NAME: str = "SynergySphere"
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://user:pass@localhost/synergy")
    JWT_SECRET: str = os.getenv("JWT_SECRET", "supersecret")
    JWT_ALGORITHM: str = "HS256"

settings = Settings()
