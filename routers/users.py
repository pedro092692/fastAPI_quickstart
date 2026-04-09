from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class User(BaseModel):
    username: str
    email: str


@router.get("/")
async def users():
    return [{"username": "pedro123"}, {"username": "maria_dv"}]


@router.post("/")
async def create_user(user: User):
    return {"message": f"User {user.username} created"}
