from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel
app = FastAPI()


#http status code
#custom error code
#error handling

@app.post("/create_user", status_code=status.HTTP_201_CREATED)
def create_user():
    return{"message":"User is created!"}

@app.get("/users")
def get_userdetail():
    return{
        "status":"success",
        "message":"user fetched!",
        "data":{"name":"ABC","age":24}
    }


@app.get("/users/{user_id}")
def get_user(user_id: int):
   if user_id != 1:
       raise HTTPException(
           status_code=404,
           detail="User not found!!"
       )
   return {
       "message":"User found",
       "data":{"id":"1","name":"Mohit", "age":29}
   }