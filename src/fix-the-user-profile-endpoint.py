# bloom-deps: fastapi==0.100.* pydantic==2.* httpx==0.24.* uvicorn==0.23.* pytest==7.* pytest-asyncio==0.21.* anyio==3.*

from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

class User:
    def __init__(self, email: str):
        self.email = email

def get_user_from_db(user_id: int):
    if user_id == 1:
        return User(email="test@example.com")
    return None

@app.get("/users/{user_id}")
async def get_user_profile(user_id: int):
    user = get_user_from_db(user_id)
    if user is None:
        return JSONResponse(status_code=404, content={"detail": "User not found"})
    return {"email": user.email}