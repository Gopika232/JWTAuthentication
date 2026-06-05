from fastapi import APIRouter ,HTTPException,status,Depends
from app.models.user import (UserRegister,UserLogin)
from app.database.mongodb import (user_collection)
from app.services.auth_service import (hash_password,verify_password)
from app.auth.jwt_handler import (create_access_token,verify_token)

router = APIRouter()

@router.get("/me")
async def get_current_user(
    current_user: dict = Depends(verify_token)
):

    return {
        "success": True,
        "user": {
            "username": current_user["username"],
            "email": current_user["email"]
        }
    }

@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register_user(user: UserRegister):

    try:
        existing_user = await user_collection.find_one(
            {"email": user.email}
        )

        if existing_user:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="User with this email already exists")

        user_dict = user.model_dump()
        user_dict["password"] = hash_password(user.password)

        result = await user_collection.insert_one(user_dict)

        return {"success": True,"message": "User registered successfully","id": str(result.inserted_id)}

    except HTTPException:
        raise

    except Exception as e:
        print("ERROR:", e)

        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail="Internal Server Error")


@router.post("/login")
async def login_user(user: UserLogin):

    db_user = await user_collection.find_one({"email": user.email})

    if not db_user:
        raise HTTPException(status_code=401,detail="Invalid email or password")

    valid_password = verify_password(user.password,db_user["password"])

    if not valid_password:

        raise HTTPException(status_code=401,detail="Invalid email or password")

    token = create_access_token({"email": db_user["email"],"username": db_user["username"]})

    return {
        "success": True,
        "message": "Login successful",
        "access_token": token,
        "token_type": "bearer"
    }
