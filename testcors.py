from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

from config import settings

app = FastAPI()

load_dotenv()

#Allowed origins for CORS
#origins = os.getenv("origin")

# secret_key = os.getenv("secret_key")
secret_key = settings.SECRET_KEY
origins = os.getenv("origin")



app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")
def home():
    return {"message":"CORS enabled for localhost:3000"}
