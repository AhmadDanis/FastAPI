from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

#Path and query param

users =[]

class User(BaseModel):
    id: int
    name:str
    age:int

@app.post("/users")
def create_user(user: User):
    users.append(user)
    return{
        "message":"user is created successfully.",
        "data":user

    }

@app.put("/users/{user_id}")
def update_user(user_id:int, user: User, notify: bool = False):
    for index, user in enumerate(users):
        if user.id == user_id:
            users[index] = user
            return {
                "message":"user is updated successfully",
                "notify":notify,
                "data":user
            }
    return {"error":"User is not found"}    
