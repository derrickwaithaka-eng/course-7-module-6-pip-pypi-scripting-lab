from datetime import datetime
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


def write_log_file(entries: list[str]) -> str:
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"
    with open(filename, "w", encoding="utf-8") as file:
        for entry in entries:
            file.write(f"{entry}\n")
    return filename


def run_automation() -> str:
    entries = [
        "User logged in",
        "User updated profile",
        fetch_post_summary(),
        "Report exported",
    ]
    return write_log_file(entries)


if __name__ == "__main__":
    output_file = run_automation()
    print(f"Log written to {output_file}")
