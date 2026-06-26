# bloom-deps: fastapi==0.115.* pydantic==2.* httpx==0.27.* uvicorn==0.30.* pytest==8.* pytest-asyncio==0.23.* anyio==4.*

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient
from pydantic import BaseModel
from typing import Optional

app = FastAPI()


class User(BaseModel):
    id: int
    email: str
    name: str


USERS_DB: dict[int, User] = {
    1: User(id=1, email="alice@example.com", name="Alice"),
    2: User(id=2, email="bob@example.com", name="Bob"),
}


def get_user_by_id(user_id: int) -> Optional[User]:
    return USERS_DB.get(user_id)


@app.get("/users/{user_id}")
async def get_user_profile(user_id: int):
    user: Optional[User] = get_user_by_id(user_id)

    if user is None:
        return JSONResponse(status_code=404, content={"detail": "User not found"})

    return JSONResponse(
        status_code=200,
        content={
            "id": user.id,
            "email": user.email,
            "name": user.name,
        },
    )