import pandas as pd

from pathlib import Path

from config.config import OUTPUT_FILE
from processors.cleaners import (
    clean_description,
    clean_excel_value
)


def export_to_excel(jobs):

    if not jobs:
        print("No jobs to export.")
        return

    cleaned_jobs = []

    for job in jobs:

        cleaned_jobs.append({

            "Job ID": job.get("slug"),
            "Title": job.get("title"),
            "Company": job.get("company_name"),
            "Location": job.get("location"),
            "Remote": job.get("remote"),

            "Job Type": ", ".join(
                job.get("job_types") or []
            ),

            "Tags": ", ".join(
                job.get("tags") or []
            ),

            "Description": clean_description(
                job.get("description")
            ),

            "URL": job.get("url"),
            "Created At": job.get("created_at")

        })

    # Convert jobs into a DataFrame
    df = pd.DataFrame(cleaned_jobs)

    # Convert Unix timestamps into readable dates
    df["Created At"] = pd.to_datetime(
    df["Created At"],
        unit="s",
        errors="coerce",
        utc=True
    ).dt.tz_localize(None)

    # Clean remaining columns
    for column in df.columns:

        df[column] = df[column].apply(
            clean_excel_value
        )

    # Remove duplicate jobs
    df.drop_duplicates(
        subset=["Job ID"],
        keep="first",
        inplace=True
    )

    # Create output directory
    output_path = Path(OUTPUT_FILE)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    # Export Excel
    df.to_excel(
        output_path,
        index=False,
        engine="openpyxl"
    )

    print("\nExcel export completed!")
    print(f"Total jobs exported: {len(df)}")
    print(f"File saved: {output_path}")