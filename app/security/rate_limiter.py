
import time
from collections import defaultdict, deque
from threading import Lock


class RateLimiter:

    def __init__(self, max_requests=10, window_seconds=60):

        self.max_requests = max_requests
        self.window_seconds = window_seconds

        self.requests = defaultdict(deque)
        self.lock = Lock()

    def is_allowed(self, agent_id):

        if not isinstance(agent_id, str) or not agent_id:
            return False

        now = time.monotonic()

        with self.lock:

            history = self.requests[agent_id]

            # Remove expired requests
            while (
                history
                and now - history[0] >= self.window_seconds
            ):
                history.popleft()

            # Enforce request limit
            if len(history) >= self.max_requests:
                return False

            history.append(now)

            return True

