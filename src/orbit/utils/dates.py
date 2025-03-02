"""Date / time helpers.

Convention across the platform: a "partition date" is a ``datetime.date`` and we
process one calendar day at a time, in **UTC**. Keep everything tz-aware.
"""
from __future__ import annotations

import datetime as _dt
from typing import Iterator

from dateutil import parser as _parser


def parse_date(value: str | _dt.date | _dt.datetime) -> _dt.date:
    """Coerce a string / datetime to a ``date``."""
    if isinstance(value, _dt.datetime):
        return value.date()
    if isinstance(value, _dt.date):
        return value
    return _parser.parse(value).date()


def add_days(d: _dt.date, n: int) -> _dt.date:
    return d + _dt.timedelta(days=n)


def date_range(start: _dt.date, end: _dt.date) -> Iterator[_dt.date]:
    """Yield every date from ``start`` to ``end`` **inclusive**."""
    cur = start
    while cur <= end:
        yield cur
        cur = cur + _dt.timedelta(days=1)


def day_bounds(d: _dt.date) -> tuple[_dt.datetime, _dt.datetime]:
    """Return the ``(start, end)`` timestamps for the calendar day ``d`` in UTC.

    Both bounds are **inclusive** of the day, so downstream filters use
    ``start <= event_ts <= end``.
    """
    # start of the day .. start of the next day
    start = _dt.datetime(d.year, d.month, d.day)
    end = start + _dt.timedelta(days=1)
    return start, end
