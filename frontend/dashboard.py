# frontend/dashboard.py
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'backend')))

import streamlit as st
import pandas as pd
from pymongo import MongoClient
from collections import Counter
import plotly.express as px

# Import Mongo URI from backend
try:
    from app.test_mongo import MONGO_URI
except ModuleNotFoundError:
    # fallback if import fails
    MONGO_URI = "mongodb+srv://architagsindigi_db_user:aKCY8By3dBwfILxW@cluster0.gahmfep.mongodb.net/jobaggregator?retryWrites=true&w=majority&appName=Cluster0"

# Set Streamlit layout
st.set_page_config(page_title="Job Aggregator Dashboard", layout="wide")

# Connect to MongoDB
client = MongoClient(MONGO_URI)
db = client["jobs_db"]
jobs_collection = db.jobs

# Fetch jobs from DB
jobs = list(jobs_collection.find())
if not jobs:
    st.warning("No jobs found in DB. Run scrapers first!")
    st.stop()

# Convert to DataFrame
df = pd.DataFrame(jobs)

# Ensure 'skills' column exists
if 'skills' not in df.columns:
    df['skills'] = [[] for _ in range(len(df))]
else:
    df['skills'] = df['skills'].apply(lambda x: x if x else [])

# Title
st.title("📊 Job Aggregator Dashboard")

# Layout: Two columns for charts
col1, col2 = st.columns(2)

# --- Pie chart: Top 10 skills ---
all_skills = [skill for sublist in df['skills'] for skill in sublist]
if all_skills:
    top_skills = Counter(all_skills).most_common(10)
    skills_df = pd.DataFrame(top_skills, columns=['Skill', 'Count'])
    fig1 = px.pie(skills_df, values='Count', names='Skill', title="Top 10 Skills")
    col1.plotly_chart(fig1, use_container_width=True)
else:
    col1.info("No skills data to display yet.")

# --- Bar chart: Top hiring companies ---
top_companies = df['company'].value_counts().head(10)
fig2 = px.bar(x=top_companies.index, y=top_companies.values,
              labels={'x':'Company', 'y':'Number of Jobs'}, title="Top Hiring Companies")
col2.plotly_chart(fig2, use_container_width=True)

# --- Table: All jobs ---
st.subheader("📋 All Jobs")
st.dataframe(df[['title', 'company', 'location', 'source']].fillna("-"))

# Optional: show total counts
st.markdown(f"**Total jobs:** {len(df)}")
st.markdown(f"**Companies covered:** {df['company'].nunique()}")
