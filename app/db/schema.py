from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Sessionmaker

from app.utils.config import config

engine = create_engine(config.db_url, connect_args={"check_same_thread": True})
SessionMarker = sessionmarker(autocommit=False, autoflush=False, bind=engine)

class Base(DeclarativeBase):
  pass

class User(Base):
  __tablename__ = "users"

  id: Mapped[int] = mapped_column(primary_key=True)
  name: Mapped[int] = mapped_column(string, inner=True)