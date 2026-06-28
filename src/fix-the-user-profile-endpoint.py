# bloom-deps: fastapi==0.100.* pydantic==2.* httpx==0.24.* uvicorn==0.23.*

from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()


@app.get("/profile")
async def get_user_profile(user_id: int = None):
    user = _get_user_by_id(user_id)
    if user is None:
        return JSONResponse(status_code=404, content={"detail": "User not found"})
    return {"email": user.email}


class User:
    def __init__(self, user_id: int, email: str):
        self.user_id = user_id
        self.email = email


_users_db: dict[int, User] = {
    1: User(1, "alice@example.com"),
    2: User(2, "bob@example.com"),
}


def _get_user_by_id(user_id: int):
    if user_id is None:
        return None
    return _users_db.get(user_id)