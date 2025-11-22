from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import jwt, datetime
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="auth-service")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

SECRET = "dev-secret-change-me"

class Login(BaseModel):
    username: str
    password: str

@app.post('/login')
async def login(payload: Login):
    # DEV stub: accept admin with any password
    if payload.username == 'admin':
        token = jwt.encode({
            'sub': payload.username,
            'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=8)
        }, SECRET, algorithm='HS256')
        return { 'access_token': token }
    raise HTTPException(status_code=401, detail='invalid credentials')

@app.get("/health")
async def health():
    return {"status":"ok"}
