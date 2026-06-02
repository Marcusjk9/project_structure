from fastapi import APIRouter, Depends

from app.services.user_service import UserService
from 
from app.db import SessionLocal
router = APIRouter()

def get_useer_service() -> UserService:
  return UserService(session=SessionLocal())

@router.get("/users")
def get_users(service, UserService):
  return {}


@router.post("/users")
def create_user(user: UserCreate, service: UserService = Depends(get_useer_service)):
  return service.create_user(user.name.strip())