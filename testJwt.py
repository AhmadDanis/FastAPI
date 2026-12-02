from fastapi import FastAPI, HTTPException, Depends, Header
from jose import jwt
from datetime import datetime, timedelta, timezone

app= FastAPI()

securekey = "mysecret"
algorith ="HS256"

#create token
def createToken(data: dict):
    to_encode = data.copy()
    expiry = datetime.now(timezone.utc) + timedelta(minutes=30)
    to_encode.update({
        "exp": expiry
    })
    token = jwt.encode(to_encode,securekey,algorithm=algorith)
    return token

#login api token generation

@app.post("/login")
def login(username:str, password:str):
    if username!="admin" or password!="1234":
        raise HTTPException(
            status_code=401,
            detail="Invalid user name and password"
        )
    token = createToken({
        "sub":username
    })
    return {"access_token": token}

#verify Token
def verify_token(token:str = Header(None)):
    try:
        payload = jwt.decode(token, securekey, algorithms=[algorith])
        return payload
    except:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

#protected route
@app.get("/secure")
def secure_data(user = Depends(verify_token)):
    return{"message":"Secure data accessed", "user": user}


#JWT - Json Web Token

