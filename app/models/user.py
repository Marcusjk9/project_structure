from pydantic import BaseModel, Field, StringConstraints
from typing import Annotated

class UserCreate(BaseModel):
  name: Annotated[str, StringConstraints(strip_whitespace=True , min_length=1)]

class UserRead(BaseModel):
  id: int
  name: str