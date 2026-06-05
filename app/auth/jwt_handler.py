from datetime import datetime, timedelta
from jose import jwt, JWTError
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.config import (JWT_SECRET_KEY,JWT_ALGORITHM,JWT_EXPIRE_MINUTES)

security = HTTPBearer()

def create_access_token(data: dict):
    payload = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=JWT_EXPIRE_MINUTES)

    payload.update({"exp": expire})
    return jwt.encode(payload,JWT_SECRET_KEY,algorithm=JWT_ALGORITHM)


from jose import JWTError

def verify_token(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials

    try:
        print("Received Token:", token)

        payload = jwt.decode(
            token,
            JWT_SECRET_KEY,
            algorithms=[JWT_ALGORITHM]
        )

        print("Payload:", payload)

        return payload

    except JWTError as e:
        print("JWT Error:", e)

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token"
        )