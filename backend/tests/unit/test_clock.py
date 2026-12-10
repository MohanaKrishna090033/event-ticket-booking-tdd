from datetime import datetime, timedelta, timezone

from app.clock import SystemClock


def test_system_clock_returns_current_time_in_utc():
    before = datetime.now(timezone.utc)

    now = SystemClock().now()

    after = datetime.now(timezone.utc)
    assert now.utcoffset() == timedelta(0)
    assert before <= now <= after
