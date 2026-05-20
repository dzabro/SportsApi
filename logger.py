# logger.py
import json
import logging
import sys
from datetime import datetime, timezone
from logging import Logger


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        log_data = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "message": record.getMessage(),
        }

        if hasattr(record, "extra_info"):
            log_data.update(record.extra_info)

        return json.dumps(log_data)


def setup_logger() -> Logger:
    service_logger = logging.getLogger("proxy_service")
    service_logger.setLevel(logging.INFO)

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(JsonFormatter())

    service_logger.addHandler(handler)
    return service_logger


logger = setup_logger()
