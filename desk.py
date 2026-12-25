# میز کار: مهارت انتخابی و درس‌های خوانده‌شده
from fastapi import APIRouter
from pydantic import BaseModel

from . import db

router = APIRouter()

class DeskPayload(BaseModel):
    email: str
    current: str
    done: dict[str, list[int]]

@router.get("/api/desk")
async def read_desk(email: str):
    return db.load("desk").get(email.strip().lower(), {"current": "", "done": {}})

@router.post("/api/desk")
async def save_desk(payload: DeskPayload):
    data = db.load("desk")
    data[payload.email.strip().lower()] = {"current": payload.current, "done": payload.done}
    db.save("desk", data)
    return {"ok": True}
