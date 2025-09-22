from .database import jobs_collection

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

    for job in dummy_jobs:
        jobs_collection.update_one(
            {"title": job["title"], "company": job["company"], "location": job["location"]},
            {"$set": job},
            upsert=True
        )

    print(f"Inserted {len(dummy_jobs)} dummy jobs into MongoDB")
