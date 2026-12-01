import time
import asyncio
from fastapi import FastAPI

app= FastAPI()

@app.get("/")
async def home():
    await asyncio.sleep(3)
    return {"message":"Aync API"}

# def task():
#     time.sleep(3)
#     return "done"

# async def task1():
#     await asyncio.sleep(3)
#     return "async done"