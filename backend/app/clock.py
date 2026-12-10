from datetime import datetime, timezone
from typing import Protocol


class Clock(Protocol):
    """Source of the current time. Services take a Clock so tests can freeze time."""

    def now(self) -> datetime: ...


class SystemClock:
    def now(self) -> datetime:
        return datetime.now(timezone.utc)
