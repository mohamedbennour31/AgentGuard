
from app.security.rate_limiter import RateLimiter


def test_requests_within_limit_are_allowed():

    limiter = RateLimiter(max_requests=3)

    assert limiter.is_allowed("agent_001")
    assert limiter.is_allowed("agent_001")
    assert limiter.is_allowed("agent_001")


def test_excessive_requests_are_blocked():

    limiter = RateLimiter(max_requests=2)

    assert limiter.is_allowed("agent_001")
    assert limiter.is_allowed("agent_001")

    assert not limiter.is_allowed("agent_001")


def test_agents_have_independent_limits():

    limiter = RateLimiter(max_requests=1)

    assert limiter.is_allowed("agent_001")
    assert limiter.is_allowed("agent_002")

    assert not limiter.is_allowed("agent_001")


def test_invalid_agent_is_rejected():

    limiter = RateLimiter()

    assert not limiter.is_allowed("")
    assert not limiter.is_allowed(None)


def test_expired_requests_are_removed():

    limiter = RateLimiter(
        max_requests=1,
        window_seconds=0.05
    )

    assert limiter.is_allowed("agent_001")

    import time
    time.sleep(0.1)

    assert limiter.is_allowed("agent_001")

