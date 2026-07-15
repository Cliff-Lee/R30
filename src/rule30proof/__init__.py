"""Exact tools for bounded investigations of Rule 30 centre traces."""

from .bitparallel import BitRow, rows_bitparallel, trace_bitparallel
from .reference import Config, rule30, rows_reference, trace_reference

__all__ = [
    "BitRow",
    "Config",
    "rule30",
    "rows_reference",
    "rows_bitparallel",
    "trace_reference",
    "trace_bitparallel",
]

__version__ = "0.1.0"

