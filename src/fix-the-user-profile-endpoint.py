from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()


@app.get("/profile")
async def get_user_profile(user=None):
    if user is None:
        return JSONResponse(status_code=404, content={"detail": "User not found"})
    return JSONResponse(status_code=200, content={"email": str(user.email)})