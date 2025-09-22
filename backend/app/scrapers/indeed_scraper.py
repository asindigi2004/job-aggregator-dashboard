from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException
from webdriver_manager.chrome import ChromeDriverManager
import time
from ..database import jobs_collection

def scrape_indeed(query="Software Engineer", location="India", max_jobs=10):
    options = Options()
    options.headless = True
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")

    try:
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        url = f"https://www.indeed.com/jobs?q={query}&l={location}"
        driver.get(url)

        # Wait for job cards to load
        try:
            job_cards = WebDriverWait(driver, 10).until(
                EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.job_seen_beacon"))
            )
        except TimeoutException:
            print("Timeout: Couldn't load Indeed jobs. Using mock data.")
            driver.quit()
            return [{"title": "Software Engineer", "company": "ABC Corp", "location": "India", "skills": [], "source": "Indeed"} for _ in range(max_jobs)]

        jobs = []
        for card in job_cards[:max_jobs]:
            try:
                title_tag = card.find_element(By.CSS_SELECTOR, "h2.jobTitle")
                company_tag = card.find_element(By.CSS_SELECTOR, "span.companyName")
                location_tag = card.find_element(By.CSS_SELECTOR, "div.companyLocation")

                job = {
                    "title": title_tag.text.strip(),
                    "company": company_tag.text.strip(),
                    "location": location_tag.text.strip(),
                    "skills": [],
                    "source": "Indeed"
                }
                jobs_collection.insert_one(job)
                jobs.append(job)
            except Exception:
                continue

        driver.quit()
        print(f"{len(jobs)} jobs inserted from Indeed")
        return jobs

    except WebDriverException:
        print("WebDriver error or Indeed blocked scraping. Using mock data.")
        return [{"title": "Software Engineer", "company": "ABC Corp", "location": "India", "skills": [], "source": "Indeed"} for _ in range(max_jobs)]
