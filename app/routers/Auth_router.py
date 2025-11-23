from fastapi import APIRouter, Depends
from app.services.Auth_service import AuthService
from app.models.Auth_model import LoginModel, RegisterModel ,LoginResponse

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register")
async def register(user: RegisterModel):
    return await AuthService.register_user(user)


@router.post("/login", response_model=LoginResponse)
async def login(user: LoginModel):
    return await AuthService.login_user(user)

@router.get("/profile")
async def profile(user=Depends(AuthService.verify_token)):
    return user



