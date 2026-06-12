import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from supabase import create_client
import os

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

def scrape_jobs():

    print("Starting scraper...")

    url = "https://remoteok.com"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:

        response = requests.get(url, headers=headers)
        response.raise_for_status()

        print("Website downloaded successfully")

        soup = BeautifulSoup(response.text, "html.parser")

        job_rows = soup.find_all("tr", class_="job")

        print(f"Found {len(job_rows)} job rows")

        if len(job_rows) > 0:
            print("\nFIRST JOB HTML:")
            print(job_rows[0].prettify()[:3000])

        saved_count = 0

        for row in job_rows:

            try:

                title_tag = row.find("h2")
                company_tag = row.find("h3")

                if not title_tag:
                    continue

                if not company_tag:
                    continue

                title = title_tag.get_text(strip=True)
                company = company_tag.get_text(strip=True)

                location_tag = row.find(class_="location")

                location = (
                    location_tag.get_text(strip=True)
                    if location_tag
                    else "Remote"
                )

                data_id = row.get("data-id")

                if data_id:
                    link = f"https://remoteok.com/remote-jobs/{data_id}"
                else:
                    link = f"https://remoteok.com/{title.lower().replace(' ','-')}"

                job_data = {
                    "title": title,
                    "company": company,
                    "location": location,
                    "salary": "Not Specified",
                    "link": link
                }

                supabase.table("jobs") \
                    .upsert(job_data, on_conflict="link") \
                    .execute()

                saved_count += 1

                print(f"Saved: {title}")

            except Exception as e:
                print("Job error:", e)

        print(f"\nFinished. Saved {saved_count} jobs.")

    except Exception as e:
        print("Scraper error:", e)


if __name__ == "__main__":
    scrape_jobs()