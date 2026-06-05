from dotenv import load_dotenv
import os

load_dotenv()

JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM")
JWT_EXPIRE_MINUTES = os.getenv("JWT_EXPIRE_MINUTES")

if not JWT_SECRET_KEY:
    raise ValueError("JWT_SECRET_KEY missing")

if not JWT_ALGORITHM:
    raise ValueError("JWT_ALGORITHM missing")

if not JWT_EXPIRE_MINUTES:
    raise ValueError("JWT_EXPIRE_MINUTES missing")

JWT_EXPIRE_MINUTES = int(JWT_EXPIRE_MINUTES)