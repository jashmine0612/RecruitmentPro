from fastapi import FastAPI
from dotenv import load_dotenv
import google.generativeai as genai
import os

from routes.screening import router as screening_router

load_dotenv()
genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)
genai.configure(api_key=GOOGLE_API_KEY)

app = FastAPI()

app.include_router(screening_router)
