from pydantic import BaseModel


class RegisterModel(BaseModel):
    email: str
    password: str

class LoginModel(BaseModel):
    email: str
    password: str

class LoginResponse(BaseModel):
    message: str
    uid: str
    id_token: str
    refresh_token: str




