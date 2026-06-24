import requests
import pandas as pd
import time

APP_ID = "ef21efe3"
APP_KEY = "2d36f1c40101106ba47cb4eeac077013"

countries = {
    "germany": "de",
    "netherlands": "nl",
    "sweden": "se"
}

search_terms = [
    "data scientist",
    "machine learning engineer",
    "data analyst",
    "AI engineer",
    "MLops engineer",
    "data engineer",
    "NLP engineer"
]

all_jobs = []

for country_name, country_code in countries.items():
    for term in search_terms:
        for page in range(1, 4):  # 3 pages per search = ~30 results each
            url = f"https://api.adzuna.com/v1/api/jobs/{country_code}/search/{page}"
            params = {
                "app_id": APP_ID,
                "app_key": APP_KEY,
                "what": term,
                "results_per_page": 50,
                "content-type": "application/json"
            }
            response = requests.get(url, params=params)
            if response.status_code == 200:
                jobs = response.json().get("results", [])
                for job in jobs:
                    all_jobs.append({
                        "country": country_name,
                        "search_term": term,
                        "title": job.get("title"),
                        "company": job.get("company", {}).get("display_name"),
                        "location": job.get("location", {}).get("display_name"),
                        "salary_min": job.get("salary_min"),
                        "salary_max": job.get("salary_max"),
                        "description": job.get("description"),
                        "created": job.get("created"),
                        "category": job.get("category", {}).get("label")
                    })
                print(f"✓ {country_name} | {term} | page {page} | {len(jobs)} jobs")
            else:
                print(f"✗ Failed: {country_name} | {term} | page {page} | status {response.status_code}")
            time.sleep(1)  # be respectful to the API

df = pd.DataFrame(all_jobs)
df.to_csv("adzuna_jobs_raw.csv", index=False)
print(f"\nDone. Total jobs collected: {len(df)}")