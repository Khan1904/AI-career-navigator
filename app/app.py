import streamlit as st
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os

# ── PAGE CONFIG ───────────────────────────────────────────
st.set_page_config(
    page_title="AI Career Navigator",
    page_icon="🎯",
    layout="wide"
)

# ── LOAD DATA ─────────────────────────────────────────────
@st.cache_data
def load_data():
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    df_jobs = pd.read_csv(os.path.join(base, "data/cleaned/adzuna_cleaned.csv"))
    df_skills = pd.read_csv(os.path.join(base, "data/cleaned/skills_cleaned.csv"))
    return df_jobs, df_skills

df_jobs, df_skills = load_data()

# ── SKILL LIST ────────────────────────────────────────────
ai_skills = [
    "python", "sql", "machine learning", "deep learning", "tensorflow",
    "pytorch", "keras", "scikit-learn", "pandas", "numpy", "tableau",
    "power bi", "spark", "hadoop", "docker", "kubernetes", "git",
    "mlops", "nlp", "computer vision", "statistics", "excel", "r",
    "azure", "aws", "gcp", "airflow", "dbt", "data engineering",
    "data analysis", "data science", "artificial intelligence",
    "neural network", "regression", "classification", "clustering",
    "visualization", "api", "java", "scala", "linux", "mongodb",
    "postgresql", "mysql", "bigquery", "looker", "snowflake"
]

# ── HELPER FUNCTIONS ──────────────────────────────────────
def categorize_job(title):
    title = str(title).lower()
    if any(x in title for x in ["machine learning", "ml engineer", "ai engineer"]):
        return "ML Engineer"
    elif any(x in title for x in ["data scientist", "data science"]):
        return "Data Scientist"
    elif any(x in title for x in ["data analyst", "analyst"]):
        return "Data Analyst"
    elif any(x in title for x in ["data engineer", "etl", "pipeline"]):
        return "Data Engineer"
    elif any(x in title for x in ["nlp", "natural language"]):
        return "NLP Engineer"
    elif any(x in title for x in ["mlops", "devops"]):
        return "MLOps Engineer"
    else:
        return "General AI Role"

tfidf = TfidfVectorizer(vocabulary=ai_skills, stop_words="english", lowercase=True)
tfidf.fit(df_jobs["description"].fillna(""))
X_tfidf = tfidf.transform(df_jobs["description"].fillna(""))
df_skill_matrix = pd.DataFrame(X_tfidf.toarray(), columns=ai_skills)
df_jobs_reset = df_jobs.reset_index(drop=True)
df_skill_matrix["career_category"] = df_jobs_reset["title"].apply(categorize_job)
career_profiles = df_skill_matrix.groupby("career_category")[ai_skills].mean()

def match_career(student_skills, target_country):
    student_text = " ".join(student_skills)
    student_vec = pd.DataFrame(
        tfidf.transform([student_text]).toarray(),
        columns=ai_skills
    )
    results = []
    for career, profile in career_profiles.iterrows():
        similarity = cosine_similarity(
            student_vec.values,
            profile.values.reshape(1, -1)
        )[0][0]
        category_jobs = df_jobs_reset[
            df_jobs_reset["title"].apply(categorize_job) == career
        ]
        country_jobs = category_jobs[
            category_jobs["country"] == target_country.lower()
        ]
        if len(country_jobs) > 0:
            avg_salary_min = country_jobs["salary_min"].median()
            avg_salary_max = country_jobs["salary_max"].median()
        else:
            avg_salary_min = df_jobs_reset["salary_min"].median()
            avg_salary_max = df_jobs_reset["salary_max"].median()
        career_skills = profile[profile > 0].index.tolist()
        gap = [s for s in career_skills if s not in student_skills]
        results.append({
            "career": career,
            "match_score": round(similarity * 100, 1),
            "salary_min": round(avg_salary_min, 0),
            "salary_max": round(avg_salary_max, 0),
            "skills_gap": gap[:5]
        })
    return sorted(results, key=lambda x: x["match_score"], reverse=True)

# ── UI ────────────────────────────────────────────────────
st.title("🎯 AI Career Navigator")
st.subheader("Find your path in the European AI & Data job market")
st.markdown("---")

col1, col2 = st.columns([1, 2])

with col1:
    st.header("Your Profile")
    selected_skills = st.multiselect(
        "Select your current skills",
        options=ai_skills,
        default=["python", "sql", "statistics"]
    )
    target_country = st.selectbox(
        "Target country",
        options=["Germany", "Netherlands"]
    )
    experience = st.radio(
        "Experience level",
        options=["Student", "Graduate", "1-2 Years"]
    )
    find_button = st.button("🔍 Find My Career Match", use_container_width=True)

with col2:
    st.header("Your Results")
    if find_button:
        if not selected_skills:
            st.warning("Please select at least one skill.")
        else:
            with st.spinner("Finding your best career matches..."):
                results = match_career(selected_skills, target_country)

            medals = ["🥇", "🥈", "🥉"]
            for i, r in enumerate(results[:3]):
                with st.expander(f"{medals[i]} {r['career']} — {r['match_score']}% match", expanded=True):
                    c1, c2 = st.columns(2)
                    with c1:
                        st.metric("Match Score", f"{r['match_score']}%")
                        st.metric("Salary Range", f"€{r['salary_min']:,.0f} — €{r['salary_max']:,.0f}")
                    with c2:
                        st.write("**Skills Gap:**")
                        if r["skills_gap"]:
                            for skill in r["skills_gap"]:
                                st.write(f"• {skill}")
                        else:
                            st.write("✅ No major gaps!")
    else:
        st.info("Fill in your profile on the left and click Find My Career Match.")