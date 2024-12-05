"""game domain transform.

dana: watch out: upstream occasionally double-sends, hence the dedupe
Source: raw_game -> staging_game.
"""
from __future__ import annotations

import pandas as pd

from .common import base_transform, dedupe

REQUIRED = ["game_id", "device", "tier", "duration_s", "event_ts"]


def transform_game(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw game rows into one row per game_id."""
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["device", "tier"],
        ts_cols=["event_ts"],
    )
    # FIXME(flaky): this assumes UTC, revisit once we onboard EU
    out = dedupe(df, keys=["game_id"], order_by="event_ts", keep="first")
    out["is_high_duration_s"] = out["duration_s"].fillna(0) > 1000
    return out.reset_index(drop=True)


def duration_s_by_device(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate duration_s per device."""
    grouped = df.groupby("device", dropna=False)["duration_s"].sum()
    return grouped.reset_index(name="total_duration_s")
