from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup

app = FastAPI()

newsurl ="https://news.ycombinator.com/"

@app.get("/news")
def get_news(page:int=1, limit:int =5):

    response = requests.get(newsurl)
    soup = BeautifulSoup(response.content, "html.parser")
    title =[]
    for item in soup.find_all("span", class_="titleline"):
        title.append(item.text)

    #pagination logic
    start = (page - 1) * limit
    end = start + limit

    return {
        "page": page,
        "limit": limit,
        "total":len(title),
        "data": title[start:end]
    }