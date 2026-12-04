#!/usr/bin/env python3
"""Report Nginx log statistics from MongoDB."""

from pymongo import MongoClient


def main():
    """Print log totals, method counts, and GET /status counts."""
    with MongoClient("mongodb://127.0.0.1:27017") as client:
        logs = client.logs.nginx
        print(f"{logs.count_documents({})} logs")
        print("Methods:")
        for method in ("GET", "POST", "PUT", "PATCH", "DELETE"):
            count = logs.count_documents({"method": method})
            print(f"\tmethod {method}: {count}")
        status_count = logs.count_documents({"method": "GET", "path": "/status"})
        print(f"{status_count} status check")


if __name__ == "__main__":
    main()
