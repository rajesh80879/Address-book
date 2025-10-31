import logging
import os
from logging.handlers import RotatingFileHandler
from .config import settings

os.makedirs(settings.LOG_DIR, exist_ok=True)


def _make_logger(name: str, level=logging.INFO, filename: str = "app.log"):
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger
    logger.setLevel(level)

    path = os.path.join(settings.LOG_DIR, filename)
    handler = RotatingFileHandler(path, maxBytes=5_000_000, backupCount=3)
    fmt = logging.Formatter("%(asctime)s — %(levelname)s — %(name)s — %(message)s")
    handler.setFormatter(fmt)
    logger.addHandler(handler)

    console = logging.StreamHandler()
    console.setFormatter(fmt)
    logger.addHandler(console)
    return logger


success_logger = _make_logger(
    "addressbook.success", level=logging.INFO, filename="success.log"
)
error_logger = _make_logger(
    "addressbook.error", level=logging.ERROR, filename="error.log"
)
