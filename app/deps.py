from fastapi import Header
from .logger import success_logger


def get_current_user(x_user: str = Header(default=None)):
    if not x_user:
        success_logger.info("Anonymous request (no X-User header)")
        return None
    success_logger.info(f"Request as user: {x_user}")
    return x_user
