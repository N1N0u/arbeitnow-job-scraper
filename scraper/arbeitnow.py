import requests
import time

from config.config import (
    API_URL,
    MAX_PAGES,
    REQUEST_TIMEOUT,
    REQUEST_DELAY,
    MAX_RETRIES
)


def scrape_jobs():

    all_jobs = []

    for page in range(1, MAX_PAGES + 1):

        print(f"\nScraping page {page}/{MAX_PAGES}...")

        for attempt in range(1, MAX_RETRIES + 1):

            try:
                response = requests.get(
                    API_URL,
                    params={"page": page},
                    timeout=REQUEST_TIMEOUT
                )

                # Handle rate limiting
                if response.status_code == 429:

                    if attempt == MAX_RETRIES:
                        print("Maximum retries reached. Stopping scraper.")
                        break

                    retry_after = response.headers.get("Retry-After")

                    if retry_after and retry_after.isdigit():
                        wait_time = int(retry_after)
                    else:
                        wait_time = 5 * (2 ** (attempt - 1))

                    print(
                        f"Rate limited. "
                        f"Retry {attempt}/{MAX_RETRIES - 1} "
                        f"after {wait_time} seconds."
                    )

                    time.sleep(wait_time)
                    continue

                response.raise_for_status()

                result = response.json()

                jobs = result.get("data", [])

                if not jobs:
                    print("No more jobs available.")
                    return all_jobs

                all_jobs.extend(jobs)

                print(f"Collected {len(jobs)} jobs.")

                time.sleep(REQUEST_DELAY)

                break

            except requests.exceptions.RequestException as error:

                print(f"Request error on page {page}: {error}")

                if attempt == MAX_RETRIES:
                    print("Maximum retries reached. Stopping scraper.")
                    break

                wait_time = 5 * (2 ** (attempt - 1))

                print(f"Retrying in {wait_time} seconds...")
                time.sleep(wait_time)

        else:
            continue

        # Stop if all retries for this page failed
        if response.status_code == 429 and attempt == MAX_RETRIES:
            break

    print(f"\nTotal collected jobs: {len(all_jobs)}")

    return all_jobs