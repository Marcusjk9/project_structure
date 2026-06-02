from pydantic_settings import BaseSettings, SettingsConfigDict

class Config(BaseSettings):
  app_name: str = "MyKewlApp"
  db_user: str = ""
  db_password: str = ""
  db_name: str = "test.db"
  model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

  @property
  def db_url(self):
    return f"sqlite:///./{self.db_name}"

config = Config()