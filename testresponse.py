from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

#response validation
#hide sensetive data
#output formatting

class User(BaseModel):
    name:str
    age:int
    password:str

class UserResponse(BaseModel):
    name:str
    age:int

@app.get("/user/", response_model=UserResponse)
def get_user():
    return { 
        "name":"danish",
        "age":12,
        "password":"12345"
    }