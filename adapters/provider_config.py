from dataclasses import dataclass
import os
import time
from collections import deque
import threading
import random


@dataclass
class ProviderConfig:
    max_requests_per_second: float = float(os.getenv("PROVIDER_RPS", "5"))
    max_retries: int = int(os.getenv("PROVIDER_MAX_RETRIES", "3"))
    base_backoff: float = float(os.getenv("PROVIDER_BACKOFF", "0.2"))  # seconds



class RateLimiter:
    def __init__(self, max_rps: float):
        self.interval = 1.0 / max_rps
        self.lock = threading.Lock()
        self.last_times = deque()

    def acquire(self):
        with self.lock:
            now = time.time()

            while self.last_times and now - self.last_times[0] > 1:
                self.last_times.popleft()

            if self.last_times:
                sleep_time = self.interval - (now - self.last_times[-1])
                if sleep_time > 0:
                    time.sleep(sleep_time)

            self.last_times.append(time.time())

def sleep_backoff(attempt: int, base: float):
    delay = base * (2 ** attempt)

    jitter = delay * 0.3 * random.random()

    time.sleep(delay + jitter)