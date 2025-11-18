import asyncio
import logging
from aiogram import Bot, Dispatcher
from config import load_settings


def setup_logging(debug: bool) -> None:
    level = logging.DEBUG if debug else logging.INFO
    logging.basicConfig(
        level = level,
        format= "%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )
async def main() -> None:
    setaings = load_settings()
    setup_logging(setup_logging)