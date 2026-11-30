from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

class User(BaseModel):
    name: str
    age: int

class userDetails(BaseModel):
    name: str
    age: int
    email: str

class Address(BaseModel):
    city:str
    pincode:int

class UserAddress(BaseModel):
    name:str
    age:int
    address:Address

@app.post("/create-useraddress")
def create_useraddress(useraddress:UserAddress):
    return{
        "message":"user address created",
        "data":useraddress
    }

@app.post("/create-userdetail")
def create_userdetail(user: userDetails):
    return {
            "message": "User details created successfully", 
            "data": user
    }
    

#Home route
@app.get("/")
def home():
    return {"message":"Welcome to the FastAPI application!"}

#About route
@app.get("/about")
def about():
    return {"message":"Welcome to the FastAPI about application!"}

#Users route
@app.get("/users")
def users():
    return {"users":['Danish', 'John', 'Alice', 'Bob']}




#optional parameter
#default parameter
#multiple query parameter

#dynamic route for user with path parameter
@app.get("/users/{user_name}")
def get_user(user_name):
    return {"user_id": user_name, "message": f"Details for user with name {user_name}"}

#query parameter route for user with query parameter
@app.get("/specificuser")
def getuser(user_name: str = None): # to handle the no parameter case optional parameter is used
    return {"specific user":user_name}


@app.get("/products")
def getproduct(limit:int=10): # to handle the no parameter case optional parameter is used
    return {"product limit":limit}

@app.get("/items")
def getproductdetail(name:str = None, price:int=0): # to handle the no parameter case optional parameter is used
    return {"Item name":name, "Item price":price}

#to post data to the server we use post method
#data validation using pydantic model
#Json Input handling using pydantic model
# Post request to create a new user
#Pydantic helps in data validation and serialization. It ensures that the incoming data adheres to the defined schema, making it easier to work with structured data in FastAPI applications.
@app.post("/create-user")
def create_user(user: User):
    return {
            "message": "User created successfully", 
            "data": user
    }




