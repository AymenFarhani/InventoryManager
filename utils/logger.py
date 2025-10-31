import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

LOG_FILE=Path("inventory.log")

def setup_logger():
    logger = logging.getLogger("inventory")
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

    handler = RotatingFileHandler(LOG_FILE, maxBytes=1_000_000, backupCount=3,encoding="utf-8")
    formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")
    handler.setFormatter(formatter)
    logger.addHandler(handler)

    ch = logging.StreamHandler()
    ch.setFormatter(formatter)
    logger.addHandler(ch)

    return logger

logger = setup_logger()
