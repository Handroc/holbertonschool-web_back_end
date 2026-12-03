#!/usr/bin/env python3
"""Translate page numbers into slice bounds."""

from typing import Tuple


def index_range(page: int, page_size: int) -> tuple[int, int]:
    """Return the start and exclusive end for a one-indexed page."""
    return (page - 1) * page_size, page * page_size
