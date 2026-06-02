from fastapi import FastAPI
from utils.config import config

app = FastAPI(T)

@app.get("/")
def root():
  return {"health": True}