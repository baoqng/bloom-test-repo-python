# bloom-deps: fastapi==0.100.* pydantic==2.* httpx==0.24.* uvicorn==0.23.* pytest==7.* pytest-asyncio==0.21.* anyio==3.*

from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()


@app.get("/profile")
async def get_user_profile(user_id: int = None):
    user = await fetch_user(user_id)
    if user is None:
        return JSONResponse(status_code=404, content={"detail": "User not found"})
    return {"email": user.email}


async def fetch_user(user_id: int):
    users = {
        1: type("User", (), {"email": "alice@example.com"})(),
        2: type("User", (), {"email": "bob@example.com"})(),
    }
    return users.get(user_id)