from fastapi import APIRouter
from .database import jobs_collection

router = APIRouter()

@router.get("/jobs")
def get_jobs():
    jobs = list(jobs_collection.find({}, {"_id": 0}))  # hide MongoDB _id
    return jobs

@router.get("/skills")
def get_top_skills():
    skill_count = {}
    for job in jobs_collection.find():
        for skill in job.get("skills", []):
            skill_count[skill] = skill_count.get(skill, 0) + 1
    # Return top 10 skills
    return dict(sorted(skill_count.items(), key=lambda x: x[1], reverse=True)[:10])

@router.get("/companies")
def get_top_companies():
    company_count = {}
    for job in jobs_collection.find():
        company = job.get("company")
        if company:
            company_count[company] = company_count.get(company, 0) + 1
    # Return top 10 companies
    return dict(sorted(company_count.items(), key=lambda x: x[1], reverse=True)[:10])
