from typing import Any
import logging
from pathlib import Path
from functools import wraps
import time
 
log_dir = Path("logs")
log_dir.mkdir(parents=True, exist_ok=True)
timestamp: str = time.strftime("%Y-%m-%d_%H-%M-%S")
log_file: Path = log_dir / f"{timestamp}.log"
 
logger: logging.Logger = logging.getLogger(name="shared_logger")
logger.setLevel(level=logging.INFO)
 
if not logger.hasHandlers():
    file_handler = logging.FileHandler(filename=log_file, mode="w", encoding="utf-8")
    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(filename)-20s line:%(lineno)-4s - %(funcName)-30s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
 
    file_handler.setFormatter(fmt=formatter)
    logger.addHandler(hdlr=file_handler)
 
 
def log(func):
    @wraps(wrapped=func)
    def wrapper(*args, **kwargs):
        logger.info(
            msg=f"Function '{func.__name__}' called with args {args}, kwargs {kwargs}"
        )
        try:
            result: Any = func(*args, **kwargs)
        except Exception as e:
            logger.error(msg=f"Error in function '{func.__name__}': {e}", exc_info=True)
            raise
        logger.info(msg=f"Function '{func.__name__}' returned value: {result}")
        return result
 
    return wrapper
