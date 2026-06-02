from fastapi import FastAPI
from app.utils.config import config

from app.api.v1 import user
from app.db.schema import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title=config.app_name)

app.add_api_route(user, prefix="/api/v1")