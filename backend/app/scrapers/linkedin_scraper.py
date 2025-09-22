import requests
import time
from bs4 import BeautifulSoup
from ..database import jobs_collection

# ---------------------- CONFIG ----------------------
SCRAPERAPI_KEY = "5e6c0154f38c372d8e49450ab9b97601"   # just the key
SCRAPERAPI_URL = "http://api.scraperapi.com"
BASE_URL = "https://www.linkedin.com/jobs/search/"


# ---------------------- FUNCTION ----------------------
def scrape_linkedin(
        query="Software Engineer",
        location="India",
        max_jobs=10,
        delay=2
):
    """
    Scrape LinkedIn jobs via ScraperAPI (free plan = HTML parsing).
    """

    jobs = []
    start = 0

    while len(jobs) < max_jobs:
        target_url = f"{BASE_URL}?keywords={query}&location={location}&start={start}"

        params = {
            "api_key": SCRAPERAPI_KEY,
            "url": target_url,
            "render": "true"
        }

        try:
            response = requests.get(SCRAPERAPI_URL, params=params, timeout=30)
            response.raise_for_status()

            # ---------------------- Parse HTML ----------------------
            soup = BeautifulSoup(response.text, "html.parser")

            # Each job card on LinkedIn
            job_cards = soup.find_all("div", class_="base-card")  # LinkedIn changes often

            if not job_cards:
                print("⚠️ No job cards found. LinkedIn might have changed HTML.")
                break

            for card in job_cards:
                title = card.find("h3", class_="base-search-card__title")
                company = card.find("h4", class_="base-search-card__subtitle")
                loc = card.find("span", class_="job-search-card__location")

                job = {
                    "title": title.get_text(strip=True) if title else "",
                    "company": company.get_text(strip=True) if company else "",
                    "location": loc.get_text(strip=True) if loc else "",
                    "skills": [],   # LinkedIn hides skills in details, skip for now
                    "source": "LinkedIn"
                }

                # Insert/update in MongoDB
                job_copy = job.copy()
                job_copy.pop("_id", None)
                jobs_collection.update_one(
                    {"title": job["title"], "company": job["company"], "location": job["location"]},
                    {"$set": job_copy},
                    upsert=True
                )

                jobs.append(job)
                if len(jobs) >= max_jobs:
                    break

            start += 25  # LinkedIn shows ~25 jobs per page
            time.sleep(delay)

        except Exception as e:
            print(f"Error fetching LinkedIn jobs: {e}")
            break

    print(f"{len(jobs)} jobs inserted from LinkedIn via ScraperAPI (HTML parsed)")
    return jobs
