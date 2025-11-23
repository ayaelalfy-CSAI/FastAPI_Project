from firebase_admin import auth
from app.models.Auth_model import RegisterModel, LoginModel , LoginResponse
import requests
from fastapi import HTTPException

FIREBASE_API_KEY =  "AIzaSyCMxG940afevrq2R7QLCgyEMOMX3yv8O_c"

class AuthService:

    @staticmethod
    async def register_user(user: RegisterModel):
        try:
            new_user = auth.create_user(
                email=user.email,
                password=user.password
            )
            return {"message": "User registered!", "uid": new_user.uid}
        except Exception as e:
            return {"error": str(e)}

    @staticmethod
    async def login_user(user: LoginModel) -> LoginResponse:
        payload = {
            "email": user.email,
            "password": user.password,
            "returnSecureToken": True
        }

        url = f"https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={FIREBASE_API_KEY}"
        response = requests.post(url, json=payload)
        result = response.json()

        if "error" in result:
            raise HTTPException(status_code=400, detail=result["error"]["message"])

        return LoginResponse(
            message="Login successful",
            uid=result["localId"],
            id_token=result["idToken"],
            refresh_token=result.get("refreshToken")
        )
    
    @staticmethod
    def verify_token(token: str):
        try:
            decoded = auth.verify_id_token(token)
            return decoded
        except Exception:
            raise HTTPException(status_code=401, detail="Invalid token")




