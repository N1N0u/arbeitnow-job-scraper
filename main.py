from scraper.arbeitnow import scrape_jobs
from exporters.excel_exporter import export_to_excel


def main():

    print("=" * 50)
    print("ARBEITNOW JOB SCRAPER")
    print("=" * 50)

    # Step 1: Collect jobs
    jobs = scrape_jobs()

    # Step 2: Export jobs
    export_to_excel(jobs)

    print("\nScraping process finished!")


if __name__ == "__main__":
    main()