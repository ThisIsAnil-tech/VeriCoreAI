import os
import sys
from loguru import logger

def setup_logger(log_level: str = "INFO"):
    """
    Sets up the loguru logger with console and file sinks.
    """
    # Remove default handler
    logger.remove()

    # Formatter definition
    log_format = (
        "<green>{time:YYYY-MM-DD HH:mm:ss.SSS}</green> | "
        "<level>{level: <8}</level> | "
        "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
        "<level>{message}</level>"
    )

    # Console output sink
    logger.add(
        sys.stderr,
        format=log_format,
        level=log_level,
        colorize=True
    )

    # Ensure log directory exists
    log_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "reports", "logs"))
    os.makedirs(log_dir, exist_ok=True)
    log_file = os.path.join(log_dir, "automation.log")

    # File logging sink
    logger.add(
        log_file,
        format="{time:YYYY-MM-DD HH:mm:ss.SSS} | {level: <8} | {name}:{function}:{line} - {message}",
        level=log_level,
        rotation="10 MB",
        retention="30 days",
        compression="zip",
        encoding="utf-8"
    )

    return logger

# Pre-initialize with defaults
log = setup_logger("INFO")
