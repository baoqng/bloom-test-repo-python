# bloom-deps: fastapi==0.115.* pydantic==2.* httpx==0.27.* uvicorn==0.30.* pytest==8.* pytest-asyncio==0.23.* anyio==4.*

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient
from typing import Optional

app = FastAPI()


class User:
    def __init__(self, user_id: int, email: str, name: str):
        self.user_id = user_id
        self.email = email
        self.name = name


# Simulated user database
_users: dict[int, User] = {
    1: User(user_id=1, email="alice@example.com", name="Alice"),
    2: User(user_id=2, email="bob@example.com", name="Bob"),
}


def get_user_by_id(user_id: int) -> Optional[User]:
    return _users.get(user_id)


@app.get("/users/{user_id}")
async def get_user_profile(user_id: int):
    user = get_user_by_id(user_id)

    if user is None:
        return JSONResponse(
            status_code=404,
            content={"detail": "User not found"},
        )

    return {
        "user_id": user.user_id,
        "email": user.email,
        "name": user.name,
    }