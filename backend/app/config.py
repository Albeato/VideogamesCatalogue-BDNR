import os
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from urllib.parse import quote_plus

from dotenv import load_dotenv

# Raíz del proyecto: backend/app/config.py -> sube dos carpetas
RAIZ = Path(__file__).resolve().parents[2]
load_dotenv(RAIZ / ".env")


@dataclass(frozen=True)
class Settings:
    mongo_user: str
    mongo_password: str
    mongo_host: str
    mongo_port: int
    mongo_db: str

    @property
    def mongo_uri(self) -> str:
        # quote_plus protege caracteres raros en la contraseña (@, :, /...)
        user = quote_plus(self.mongo_user)
        pwd = quote_plus(self.mongo_password)
        return (
            f"mongodb://{user}:{pwd}@{self.mongo_host}:{self.mongo_port}"
            "/?authSource=admin"
        )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings(
        mongo_user=os.getenv("MONGO_USER", "admin"),
        mongo_password=os.getenv("MONGO_PASSWORD", ""),
        mongo_host=os.getenv("MONGO_HOST", "localhost"),
        mongo_port=int(os.getenv("MONGO_PORT", "27018")),
        mongo_db=os.getenv("MONGO_DB", "videojuegos"),
    )