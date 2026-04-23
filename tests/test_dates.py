"""Tests for orbit.utils.dates.

These cover the pure date helpers -- no pandas needed here.
"""
from __future__ import annotations

import datetime as dt

from orbit.utils import dates


def test_parse_date_from_string():
    assert dates.parse_date("2024-03-01") == dt.date(2024, 3, 1)


def test_parse_date_from_datetime():
    assert dates.parse_date(dt.datetime(2024, 3, 1, 23, 59)) == dt.date(2024, 3, 1)


def test_parse_date_passthrough_for_date():
    d = dt.date(2024, 1, 15)
    assert dates.parse_date(d) is d


def test_add_days():
    assert dates.add_days(dt.date(2024, 2, 28), 2) == dt.date(2024, 3, 1)
    assert dates.add_days(dt.date(2024, 3, 1), -1) == dt.date(2024, 2, 29)


def test_date_range_is_inclusive():
    start = dt.date(2024, 3, 1)
    end = dt.date(2024, 3, 4)
    got = list(dates.date_range(start, end))
    assert got == [
        dt.date(2024, 3, 1),
        dt.date(2024, 3, 2),
        dt.date(2024, 3, 3),
        dt.date(2024, 3, 4),
    ]


def test_date_range_single_day():
    d = dt.date(2024, 3, 1)
    assert list(dates.date_range(d, d)) == [d]


def test_date_range_empty_when_start_after_end():
    start = dt.date(2024, 3, 5)
    end = dt.date(2024, 3, 1)
    assert list(dates.date_range(start, end)) == []


def test_day_bounds_spans_exactly_24h():
    # We only assert the width of the window here; the exact tz handling of the
    # bounds is exercised through the orders transform, not pinned down here.
    start, end = dates.day_bounds(dt.date(2024, 3, 1))
    assert end - start == dt.timedelta(days=1)
    assert start.year == 2024 and start.month == 3 and start.day == 1
