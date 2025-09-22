# Job Aggregator Dashboard

## Project Overview
The **Job Aggregator Dashboard** is a full-stack application that scrapes job listings from platforms like **LinkedIn** and **Indeed**, stores them in **MongoDB**, and provides an interactive **Streamlit dashboard** to visualize the data. It enables users to explore the top hiring companies, in-demand skills, and detailed job listings in a clean, user-friendly interface.

---

## Features
- **Job Scraping:** Collects jobs from LinkedIn and Indeed.  
- **MongoDB Storage:** Stores job data in a central database.  
- **Streamlit Dashboard:**  
  - Pie chart of top 10 skills  
  - Bar chart of top hiring companies  
  - Table of all jobs (title, company, location, source)  
- **Dockerized:** Easily deploy backend, frontend, and MongoDB using `docker-compose`.  

---

## Tech Stack
- **Backend:** FastAPI, Python, Pymongo  
- **Frontend:** Streamlit, Plotly  
- **Database:** MongoDB (Atlas or local)  
- **Scraping:** Selenium, BeautifulSoup, Requests  
- **Containerization:** Docker & Docker Compose  

---

## Setup & Run Instructions

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd job-aggregator-dashboard
```

### 2. Dockerized Setup
Make sure **Docker Desktop** is running.

```bash
docker-compose up --build
```

- Backend API will be available at: `http://localhost:8000`  
- Streamlit Dashboard will be available at: `http://localhost:8501`

### 3. Run Scrapers
To populate the database (optional if using mock data):
```bash
docker exec -it <backend_container_name> python -m app.run_scrapers
```

---

## Screenshots
*(Add screenshots here after running the dashboard)*

- Dashboard home view  
- Pie chart: Top 10 skills  
- Bar chart: Top hiring companies  
- Table: All jobs  

---

## Notes
- If scrapers are blocked (e.g., captchas), mock data is used.  
- MongoDB Atlas is used by default; you can replace with a local MongoDB URI in `backend/app/database.py`.

---

## Future Improvements
- Add more job platforms (Glassdoor, Indeed advanced search).  
- Skill extraction with NLP for better analytics.  
- User authentication for personalized job alerts.