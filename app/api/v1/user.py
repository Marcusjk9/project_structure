from fastapi import APIRouter, Depends

from app.services.user_service import UserService
from app.models.user import UserCreate
from app.db import SessionLocal

router = APIRouter()

def get_user_service() -> UserService:
  return UserService(session=SessionLocal())

@router.get("/users")
def get_users(service: UserService = Depends(get_user_service)):
  return service.list_users()


@router.post("/users")
def create_user(user: UserCreate, service: UserService = Depends(get_user_service)):
  return service.create_user(user.name.strip())