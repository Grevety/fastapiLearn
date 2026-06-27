# 读取环境变量的类：比如使用postgreSQL需要读取.env下的数据
from pydantic_settings import BaseSettings,SettingsConfigDict

class Settings(BaseSettings):
    # 1、声明读哪些配置项
    DATABASE_URL : str
    # 2、配置从哪里读
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"  # 遇到没有生命的配置项怎么操作
    )

# settings = Settings()
# print(settings.DATABASE_URL)