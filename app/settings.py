from pydantic import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str= "vetty-crypto-api"
    APP_VERSION: str="1.0"
    JWT_SECRET: str="Adarshsvettysecret"
    JWT_ALGORITHM: str="HS256"