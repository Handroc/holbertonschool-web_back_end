#!/usr/bin/env python3
"""Paginate baby names by row index so deletions do not shift pages."""

import csv
from pathlib import Path


class Server:
    """Paginate a database of popular baby names."""

    DATA_FILE = Path(__file__).resolve().parents[1] / "Popular_Baby_Names.csv"

    def __init__(self):
        """Initialize the dataset and indexed dataset caches."""
        self.__dataset = None
        self.__indexed_dataset = None

    def dataset(self) -> list[list]:
        """Return the cached CSV rows without the header."""
        if self.__dataset is None:
            with open(self.DATA_FILE, encoding="utf-8", newline="") as file:
                reader = csv.reader(file)
                next(reader, None)
                self.__dataset = list(reader)
        return self.__dataset

    def indexed_dataset(self) -> dict[int, list]:
        """Return rows keyed by their original zero-based positions."""
        if self.__indexed_dataset is None:
            self.__indexed_dataset = dict(enumerate(self.dataset()))
        return self.__indexed_dataset

    def get_hyper_index(self, index: int = None, page_size: int = 10) -> dict:
        """Return a page starting at the requested index, skipping gaps."""
        if index is None:
            index = 0
        assert type(index) is int and index >= 0
        assert type(page_size) is int and page_size > 0
        end = len(self.dataset())
        assert index < end

        rows = self.indexed_dataset()
        data = []
        cursor = index
        while cursor < end and len(data) < page_size:
            if cursor in rows:
                data.append(rows[cursor])
            cursor += 1

        while cursor < end and cursor not in rows:
            cursor += 1

        return {
            "index": index,
            "next_index": cursor if cursor < end else None,
            "page_size": len(data),
            "data": data,
        }
