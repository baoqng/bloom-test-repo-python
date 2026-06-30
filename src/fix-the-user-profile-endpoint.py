# bloom-deps: fastapi==0.100.* pydantic==2.* httpx==0.24.* uvicorn==0.23.*

from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

class User:
    def __init__(self, email: str):
        self.email = email

def get_user(user_id: int):
    users = {
        1: User(email="user1@example.com"),
        2: User(email="user2@example.com"),
    }
    return users.get(user_id)

@app.get("/users/{user_id}/profile")
async def get_user_profile(user_id: int):
    user = get_user(user_id)
    if user is None:
        return JSONResponse(status_code=404, content={"detail": "User not found"})
    return {"email": user.email}