# bloom-deps: fastapi==0.100.* pydantic==2.* httpx==0.24.* uvicorn==0.23.* pytest==7.* pytest-asyncio==0.21.*

from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

class User:
    def __init__(self, email: str):
        self.email = email

def get_user_from_db(user_id: int):
    # Simulated DB lookup; returns None if not found
    fake_db = {
        1: User(email="alice@example.com"),
        2: User(email="bob@example.com"),
    }
    return fake_db.get(user_id)

@app.get("/profile/{user_id}")
async def get_user_profile(user_id: int):
    user = get_user_from_db(user_id)
    if user is None:
        return JSONResponse(status_code=404, content={"detail": "User not found"})
    return JSONResponse(status_code=200, content={"email": user.email})