from fastapi import APIRouter

from app.services.user_service import UserService
from app.db import SessionLocal
app = APIRouter()

def get_useer_service() -> UserService:
  return UserService(session=SessionLocal())

@app.get("/users")
def get_users(service, UserService):
  return {}