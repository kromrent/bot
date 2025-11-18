from dataclasses import dataclass
from pathlib import Path
import os # import os — стандартный модуль Python для работы с операционной системой: переменные окружения, пути, процессы и т.д. Нам нужен, чтобы прочитать os.getenv("BOT_TOKEN").
from dotenv import load_dotenv #берем функцию из пакета python-dotenv. load_dotenv() загружает пары ключ=значение из .env


@dataclass(frozen=True)
class Settings:
    bot_token: str
    cache_dir: Path = Path("cache")
    cookies_path: Path = Path("coockies") / "cookies.txt"
    assets_dir: Path = Path("assets")
    debug: bool = False

def load_settings() -> Settings:
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise RuntimeError("BOT_TOKEN is not set")
    return Settings(bot_token=token)