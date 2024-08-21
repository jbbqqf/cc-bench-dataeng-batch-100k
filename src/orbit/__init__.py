"""Orbit -- batch data platform for the retail analytics team.

Layers: raw -> staging -> marts (+ a small feature store for the ranking models).
See README.md for the architecture overview.
"""
from .config import PROJECT_ID, REGION, settings

__all__ = ["settings", "PROJECT_ID", "REGION", "__version__"]

__version__ = "0.14.2"
