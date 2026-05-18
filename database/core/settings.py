from typing import Final

from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()


class DBSettings(BaseSettings):
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_HOST: str
    POSTGRES_PORT: str
    POSTGRES_DB: str

    class Config:
        _case_sensitive = True

    @property
    def connection_string(self) -> str:
        return (
            f"{db_settings.POSTGRES_USER}:{db_settings.POSTGRES_PASSWORD}@"
            f"{db_settings.POSTGRES_HOST}:{db_settings.POSTGRES_PORT}/"
            f"{db_settings.POSTGRES_DB}"
        )


SRID: Final = 2180
"""
SRID - Spatial Reference System Identifier
identifier specifying coordinate system, projection
and datum for spacial data
"""

db_settings: Final = DBSettings()
