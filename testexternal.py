from fastapi import FastAPI
import requests
#from pydantic import BaseModel

#response = requests.get("https://jsonplaceholder.typicode.com/posts")
#data = response.json()

app = FastAPI()

#get all data
@app.get("/posts")
def get_posts():
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)
    if response.status_code != 200:
        return {"error": "Posts not found"}
    data = response.json()
    return data

#single post
@app.get("/posts/{post_id}")
def get_post(post_id: int):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    response = requests.get(url)
    if response.status_code ==404:
        return {"error": "Post not found"}
    data = response.json()
    return data



