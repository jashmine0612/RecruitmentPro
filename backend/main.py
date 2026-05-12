from fastapi import FastAPI
from dotenv import load_dotenv
import google.generativeai as genai
import os

from routes.screening import router as screening_router

load_dotenv()

GOOGLE_API_KEY = os.getenv("AIzaSyCMW7UpOK3WKTUQIMtkMOX9ro9SRq7m9UQ")

genai.configure(api_key=GOOGLE_API_KEY)

app = FastAPI()

app.include_router(screening_router)