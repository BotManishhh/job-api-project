from fastapi import FastAPI
from dotenv import load_dotenv
from supabase import create_client
import os

load_dotenv()

app = FastAPI()

supabase = create_client(
    os.getenv("SUPABASE_URL"),
    os.getenv("SUPABASE_KEY")
)

@app.get("/")
def home():
    return {"status": "running"}

@app.get("/jobs")
def jobs(location: str = None):

    query = (
        supabase
        .table("jobs")
        .select("*")
    )

    if location:
        query = query.eq("location", location)

    response = query.execute()

    return response.data

@app.get("/search")
def search(keyword: str):

    response = (
        supabase
        .table("jobs")
        .select("*")
        .ilike("title", f"%{keyword}%")
        .execute()
    )

    return response.data