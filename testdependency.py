from fastapi import FastAPI, Depends, Header,HTTPException

app = FastAPI()

def verifytoken(token: str = Header(None)):
    if token!="mysec":
        return HTTPException(
            status_code=401,
            detail="Unauthorized"
        )
    return {"user": "Autorize user"}

@app.get("/secure-data")
def secure_data(user = Depends(verifytoken)):
    return{
        "messsage":"Secure data accessed",
        "user": user
    }


def commonLogic():
    return{
        "message":"Common logic executed..."
    }

@app.get("/home")
def home(data= Depends(commonLogic)):
    return data

def get_currentUser():
    return{"user":"Mohit"}
#Reusable feature
@app.get("/profile")
def profile(user = Depends(get_currentUser)):
    return user

@app.get("/dashboard")
def dashboard(user = Depends(get_currentUser)):
    return user

#Auth example