from pydantic_settings import BaseSettings , SettingsConfigDict

class Settings(BaseSettings):
    gemini_api_key:str
    chatgpt_api_key:str
    claude_api_key:str
    model_config=SettingsConfigDict(env_file=".env")

setting=Settings()
