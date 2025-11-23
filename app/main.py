from fastapi import FastAPI, Depends
import app.core.firebase_config
from app.routers.Auth_router import router as auth_router


app = FastAPI()

app.include_router(auth_router)

