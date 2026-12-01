from fastapi import FastAPI, status, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
app = FastAPI()

#Httpexception
#custom exception
#Global error

class UserNotFoundException(Exception):
    def __init__(self, name:str):
        self.name =name

@app.exception_handler(UserNotFoundException)
def user_not_found_handler(request:Request, exc: UserNotFoundException):
    return JSONResponse(
        status_code=404,
        content={
            "status":"error",
            "message":f"User {exc.name} not found"
        }
    )

@app.get("/users/{name}")
def get_user(name: str):
    #custom error
    if name !="Mohit":
        raise UserNotFoundException(name)
    return {
        "data":{"name":name}
    }

# @app.get("/users/{user_id}")
# def get_user(user_id: int):
#     #custom error
#     if user_id !=1:
#         raise HTTPException(
#             status_code=404,
#             detail="User not found"
#         )
#     return {
#         "data":{"id":1, "name":"Mohit"}
#     }