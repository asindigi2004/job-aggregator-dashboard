from .scrapers.indeed_scraper import scrape_indeed
from .scrapers.linkedin_scraper import scrape_linkedin
from .database import jobs_collection

def upsert_jobs(jobs):
    for job in jobs:
        job_copy = job.copy()
        job_copy.pop("_id", None)  # remove _id if present
        jobs_collection.update_one(
            {"title": job["title"], "company": job["company"], "location": job["location"]},
            {"$set": job_copy},
            upsert=True
        )

def seed_dummy_jobs():
    dummy_jobs = [
        {
            "title": "Software Engineer",
            "company": "Google",
            "location": "Bangalore, India",
            "skills": ["Python", "Django", "REST"],
            "source": "Dummy"
        },
        {
            "title": "Data Scientist",
            "company": "Amazon",
            "location": "Hyderabad, India",
            "skills": ["Python", "Pandas", "ML"],
            "source": "Dummy"
        },
        {
            "title": "Backend Developer",
            "company": "Flipkart",
            "location": "Bangalore, India",
            "skills": ["Java", "Spring Boot", "MongoDB"],
            "source": "Dummy"
        },
        {
            "title": "Frontend Developer",
            "company": "Microsoft",
            "location": "Noida, India",
            "skills": ["React", "JavaScript", "CSS"],
            "source": "Dummy"
        },
    ]
    upsert_jobs(dummy_jobs)
    print(f"✅ Inserted {len(dummy_jobs)} dummy jobs into MongoDB")

def run_all_scrapers():
    print("Starting scrapers...")

    try:
        indeed_jobs = scrape_indeed()
        upsert_jobs(indeed_jobs)
        print(f"Inserted/Updated {len(indeed_jobs)} jobs from Indeed.")
    except Exception as e:
        print(f"⚠️ Indeed scraper failed: {e}")

    try:
        linkedin_jobs = scrape_linkedin()
        upsert_jobs(linkedin_jobs)
        print(f"Inserted/Updated {len(linkedin_jobs)} jobs from LinkedIn.")
    except Exception as e:
        print(f"⚠️ LinkedIn scraper failed: {e}")
        print("👉 Falling back to dummy data...")
        seed_dummy_jobs()

    print("Scraping finished.")

if __name__ == "__main__":
    run_all_scrapers()
