#!/usr/bin/env python3
"""Paginate the popular baby names dataset."""

import csv
from pathlib import Path
from typing import Tuple


def index_range(page: int, page_size: int) -> tuple[int, int]:
    """Return the start and exclusive end for a one-indexed page."""
    return (page - 1) * page_size, page * page_size


class Server:
    """Paginate a database of popular baby names."""

    DATA_FILE = Path(__file__).resolve().parents[1] / "Popular_Baby_Names.csv"

    def __init__(self):
        """Initialize the dataset cache."""
        self.__dataset = None

    def dataset(self) -> list[list]:
        """Return the cached CSV rows without the header."""
        if self.__dataset is None:
            with open(self.DATA_FILE, encoding="utf-8", newline="") as file:
                reader = csv.reader(file)
                next(reader, None)
                self.__dataset = list(reader)
        return self.__dataset

    def get_page(self, page: int = 1, page_size: int = 10) -> list[list]:
        """Return the requested page, or an empty list past the end."""
        assert type(page) is int and page > 0
        assert type(page_size) is int and page_size > 0
        start, end = index_range(page, page_size)
        return self.dataset()[start:end]
