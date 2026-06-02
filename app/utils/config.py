from pydantic_settings import Basesettings, SettingsconfigDICT

class Config(Basesettings):
  app_name: str = MyKewlApp
  db_user: str = ""
  db_password: str = ""
  db_name: str = "test.db"
  model_config = SettingsconfigDICT(env_file=".env", env_file_encoding="utf-8")

  @property
  def db_url(self):
    return {"sqlite:///./{self.db_name}"}

config = Config()