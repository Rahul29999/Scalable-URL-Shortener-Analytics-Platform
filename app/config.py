import os
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./shortener.db")
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/1")
BASE_URL = os.getenv("BASE_URL", "http://localhost:8000")
