# bloom-deps: fastapi==0.100.* pydantic==2.* httpx==0.24.* uvicorn==0.23.*

from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

class User:
    def __init__(self, email: str, name: str):
        self.email = email
        self.name = name

# Simulated user store
_users: dict[int, User] = {
    1: User(email="alice@example.com", name="Alice"),
    2: User(email="bob@example.com", name="Bob"),
}

def get_user_by_id(user_id: int):
    return _users.get(user_id, None)

@app.get("/users/{user_id}/profile")
async def get_user_profile(user_id: int):
    user = get_user_by_id(user_id)
    if user is None:
        return JSONResponse(status_code=404, content={"detail": "User not found"})
    return JSONResponse(status_code=200, content={"email": user.email, "name": user.name})