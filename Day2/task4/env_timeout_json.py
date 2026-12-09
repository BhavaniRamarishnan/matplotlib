import json
import os
import requests
from dotenv import load_dotenv


def safe_get(url: str, headers: dict | None = None, timeout: float = 5, max_retries: int = 3):
    for attempt in range(1, max_retries + 1):
        try:
            response = requests.get(url, headers=headers, timeout=timeout)
            response.raise_for_status()
            return response
        except requests.exceptions.Timeout:
            if attempt == max_retries:
                return None
        except requests.exceptions.ConnectionError as err:
            print(f"Connection error: {err}")
            return None
        except requests.exceptions.HTTPError:
            raise
    return None


def main():
    load_dotenv()
    api_key = os.getenv("API_KEY")

    # 1. Call /headers with X-API-Key and timeout=5
    try:
        res = requests.get(
            "https://httpbin.org/headers",
            headers={"X-API-Key": api_key},
            timeout=5,
        )
        res.raise_for_status()
        headers_data = res.json().get("headers", {})
        received_key = headers_data.get("X-Api-Key") or headers_data.get("X-API-Key")
        print(f"Server received key: {received_key}")
    except requests.exceptions.Timeout:
        print("Timeout after 5 seconds: please try again")
    except requests.exceptions.ConnectionError as err:
        print(f"Connection error: {err}")
    except requests.exceptions.HTTPError as err:
        print(f"HTTP error: {err}")

    # 2. Call /delay/10 with a 3-second timeout
    try:
        requests.get("https://httpbin.org/delay/10", timeout=3)
    except requests.exceptions.Timeout:
        print("Timeout after 3 seconds: please try again")
    except requests.exceptions.ConnectionError as err:
        print(f"Connection error: {err}")

    # 3. Trigger and handle HTTP 500 via raise_for_status()
    try:
        err_res = requests.get("https://httpbin.org/status/500", timeout=5)
        err_res.raise_for_status()
    except requests.exceptions.HTTPError as err:
        if err.response is not None and err.response.status_code == 500:
            print("Server error 500 handled")
        else:
            print(f"HTTP error: {err}")
    except (requests.exceptions.Timeout, requests.exceptions.ConnectionError) as err:
        print(f"Network error: {err}")

    # 4. Parse nested JSON with .get() and save to result.json
    try:
        json_res = requests.get("https://httpbin.org/json", timeout=5)
        json_res.raise_for_status()
        payload = json_res.json()

        slideshow = payload.get("slideshow", {})
        slides = slideshow.get("slides", [])
        first_slide = slides[0] if slides else {}

        summary = {
            "api_key_used": api_key,
            "slideshow": {
                "title": slideshow.get("title"),
                "author": slideshow.get("author"),
                "first_slide": {
                    "title": first_slide.get("title"),
                    "type": first_slide.get("type"),
                },
            },
        }

        with open("result.json", "w", encoding="utf-8") as out_file:
            json.dump(summary, out_file, indent=2)
    except (requests.exceptions.Timeout, requests.exceptions.ConnectionError, requests.exceptions.HTTPError) as err:
        print(f"Error fetching nested JSON: {err}")

    # 5. Bonus: safe_get with up to 3 retries on timeout
    retry_res = safe_get("https://httpbin.org/delay/10", timeout=3, max_retries=3)
    if retry_res is None:
        print("safe_get gave up after 3 timeout attempts")


if __name__ == "__main__":
    main()