#OAuth+JWT +password hashing
from fastapi import FastAPI, HTTPException, Depends
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from passlib.context import CryptContext

app= FastAPI()

#JWT Config
securekey = "mysecret"
algorith ="HS256"
access_token_expiry_minutes = 30

#Password Hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

#OAuthSetup
oauth2_schema = OAuth2PasswordBearer(tokenUrl="login")

#Dummy user db
fake_userdb = {
    "admin":{
        "username":"admin",
        "hashed_password": pwd_context.hash("1234")
    }
}

#hash Password
def hash_password(password:str):
    return pwd_context.hash(password)

#verify password
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password,hashed_password)

#create token
def createToken(data: dict):
    to_encode = data.copy()
    expiry = datetime.now(timezone.utc) + timedelta(minutes=30)
    to_encode.update({
        "exp": expiry
    })
    token = jwt.encode(to_encode,securekey,algorithm=algorith)
    return token

#login api oAuth2 form

@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = fake_userdb.get(form_data.username)
    if not user or not verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )
    access_token = createToken({"sub":form_data.username})
    return {
        "access_token":access_token,
        "token_type":"bearer"
    }

#Verify Token
def verify_token(token:str = Depends(oauth2_schema)):
    try:
        payload = jwt.decode(token, securekey,algorithms=[algorith])
        username = payload.get("sub")
        if username is None:
             raise HTTPException(
                        status_code=401,
                        detail="Invalid token"
                    )
        return username
    except jwt.JWTError:
         raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

#Protected route
@app.get("/secure")
def secure_data(user = Depends(verify_token)):
    return{"message":"Hello {user}, you have secure data accessed", "user": user}
    
    


