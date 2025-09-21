import logging
import coloredlogs
from logging.handlers import RotatingFileHandler
from app.core import SETTINGS
import os

# Define log file path
LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)
LOG_FILE_PATH = os.path.join(LOG_DIR, "app.log")

# Define maximum log file size (in bytes) and backup count
MAX_LOG_FILE_SIZE = 5 * 1024 * 1024  # 5 MB
BACKUP_COUNT = 3

# Create a logger
LOGGER = logging.getLogger(__name__)
LOGGER.setLevel(logging.DEBUG)

# Create a formatter
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

# Create a rotating file handler
file_handler = RotatingFileHandler(
    LOG_FILE_PATH, maxBytes=MAX_LOG_FILE_SIZE, backupCount=BACKUP_COUNT
)
file_handler.setFormatter(formatter)
LOGGER.addHandler(file_handler)

# Install coloredlogs for colored console output
coloredlogs.install(
    level=SETTINGS.LOG_LEVEL,
    logger=LOGGER,
    fmt="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
