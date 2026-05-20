import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s:%(name)s:%(message)s",
)
logger = logging.getLogger("sports_proxy")


class AuditLogger:
    def __init__(self, request_id: str):
        self.request_id = request_id

    def info(self, **fields):
        logger.info(self._format("INFO", **fields))

    def warning(self, **fields):
        logger.warning(self._format("WARN", **fields))

    def error(self, **fields):
        logger.error(self._format("ERROR", **fields))

    def _format(self, level: str, **fields):
        base = {
            "requestId": self.request_id,
            "level": level,
            **fields,
        }
        return " ".join(f"{k}={v}" for k, v in base.items())
