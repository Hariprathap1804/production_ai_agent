import logging
import sys

from pythonjsonlogger.json import JsonFormatter


logger = logging.getLogger("production-ai-agent")

logger.setLevel(logging.INFO)

handler = logging.StreamHandler(sys.stdout)

formatter = JsonFormatter(
    "%(asctime)s %(levelname)s %(message)s"
)

handler.setFormatter(formatter)

logger.handlers.clear()

logger.addHandler(handler)