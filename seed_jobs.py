from dotenv import load_dotenv
from supabase import create_client
import os

load_dotenv()

supabase = create_client(
    os.getenv("SUPABASE_URL"),
    os.getenv("SUPABASE_KEY")
)

jobs = [
    {
        "title": "Python Developer",
        "company": "Tech Corp",
        "location": "Remote",
        "salary": "$5000/month",
        "link": "job1"
    },
    {
        "title": "AI Engineer",
        "company": "OpenAI Startup",
        "location": "India",
        "salary": "$7000/month",
        "link": "job2"
    },
    {
        "title": "Backend Developer",
        "company": "Cloud Systems",
        "location": "USA",
        "salary": "$6000/month",
        "link": "job3"
    }
]

for job in jobs:
    supabase.table("jobs").upsert(
        job,
        on_conflict="link"
    ).execute()

print("Jobs inserted successfully")