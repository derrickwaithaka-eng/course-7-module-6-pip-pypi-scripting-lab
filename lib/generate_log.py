from datetime import datetime
from typing import Iterable, Optional
import requests


def fetch_post_summary(url: str = "https://jsonplaceholder.typicode.com/posts/1") -> str:
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            return f"Fetched post #{data.get('id', 'N/A')}: {data.get('title', 'No title found')}"
        return f"Request failed with status code {response.status_code}"
    except requests.RequestException as exc:
        return f"Request error: {exc}"


def write_log_file(entries: Iterable[str], filename: Optional[str] = None) -> str:
    output_name = filename or f"log_{datetime.now().strftime('%Y%m%d')}.txt"
    with open(output_name, "w", encoding="utf-8") as file:
        for entry in entries:
            file.write(f"{entry}\n")
    return output_name


def generate_log(
    entries: Optional[Iterable[str]] = None,
    filename: Optional[str] = None,
    url: str = "https://jsonplaceholder.typicode.com/posts/1",
) -> str:
    log_entries = (
        list(entries)
        if entries is not None
        else [
            "User logged in",
            "User updated profile",
            fetch_post_summary(url),
            "Report exported",
        ]
    )
    return write_log_file(log_entries, filename=filename)


if __name__ == "__main__":
    output_file = generate_log()
    print(f"Log written to {output_file}")