import random
from datetime import date
from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field

from . import db, desk, english
from .questions import INTERESTS, QUESTIONS, TOPICS

BASE = Path(__file__).resolve().parent
app = FastAPI(title="SkillNav MVP", version="1.0.0")
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")
templates = Jinja2Templates(directory=BASE / "templates")

class RegisterPayload(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    email: str
    birth_date: date

app.include_router(english.router)
app.include_router(desk.router)

class StartPayload(BaseModel):
    email: str
    skill: str

class AssessmentPayload(StartPayload):
    answers: list[int]

def load_attempts():
    return db.load("attempts")

def save_attempts(data):
    db.save("attempts", data)

def load_interests():
    return db.load("interests")

def user_key(email):
    return email.strip().lower()

def error(message, status=400):
    return JSONResponse({"ok": False, "message": message}, status_code=status)

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
    request=request,
    name="index.html",
    context={}
)

@app.post("/api/register")
async def register(payload: RegisterPayload):
    key = user_key(payload.email)
    user = db.get_user(key)
    if user is None:  # بار اول؛ بعد از آن اطلاعات ذخیره‌شده‌ی پروفایل ملاک است
        db.save_user(key, payload.name.strip(), payload.birth_date.isoformat())
    return {**profile_of(key), "attempts": load_attempts().get(key, {}),
            "interests": load_interests().get(key, [])}

def age_on_today(birth):
    today = date.today()
    return today.year - birth.year - ((today.month, today.day) < (birth.month, birth.day))

def profile_of(key):
    user = db.get_user(key)
    age = age_on_today(date.fromisoformat(user["birth_date"]))
    panel = "teen" if age <= 15 else "adult"
    return {"ok": True, **user, "age": age, "panel": panel,
            "panel_title": "پنل نوجوان" if panel == "teen" else "پنل بزرگسال"}

class ProfilePayload(BaseModel):
    email: str
    name: str
    birth_date: date
    avatar: str = ""

@app.post("/api/profile")
async def update_profile(payload: ProfilePayload):
    key = user_key(payload.email)
    if db.get_user(key) is None:
        return error("کاربر پیدا نشد.", 404)
    if len(payload.name.strip()) < 2:
        return error("نام و نام خانوادگی را کامل بنویس.")
    if not 5 <= age_on_today(payload.birth_date) <= 100:
        return error("تاریخ تولد درست به نظر نمی‌رسد.")
    if payload.avatar and (not payload.avatar.startswith("data:image/jpeg;base64,") or len(payload.avatar) > 200_000):
        return error("تصویر پذیرفته نشد.")
    db.save_user(key, payload.name.strip(), payload.birth_date.isoformat(), payload.avatar)
    return profile_of(key)

@app.get("/api/skills")
async def skills():
    return {"skills": [
        {"id":"wordpress","name":"WordPress","group":"طراحی و توسعه وب"},
        {"id":"uiux","name":"UI/UX Design","group":"طراحی محصول"},
        {"id":"frontend","name":"Front-end Development","group":"توسعه وب"},
        {"id":"backend","name":"Back-end Development","group":"توسعه نرم‌افزار"},
        {"id":"seo","name":"SEO","group":"رشد و بهینه‌سازی"},
        {"id":"game","name":"Game Development","group":"توسعه بازی"}
    ]}

@app.post("/api/assessment/start")
async def start_assessment(payload: StartPayload):
    if payload.skill not in QUESTIONS:
        return error("این آزمون وجود ندارد.", 404)
    data = load_attempts()
    mine = data.setdefault(user_key(payload.email), {})
    if payload.skill in mine:
        return error("قبلاً وارد این آزمون شده‌ای.", 409)

    questions, key = [], []
    for qid, item in enumerate(QUESTIONS[payload.skill]):
        order = random.sample(range(4), 4)
        key.append(order.index(0))  # جای گزینه‌ی درست، فقط سمت سرور می‌ماند
        options = [{"id": i, "text": item["options"][n]} for i, n in enumerate(order)]
        questions.append({"id": qid, "text": item["text"], "options": options})
    random.shuffle(questions)
    mine[payload.skill] = {"score": None, "key": key}
    save_attempts(data)
    return {"ok": True, "questions": questions}

@app.post("/api/assessment")
async def assessment(payload: AssessmentPayload):
    data = load_attempts()
    attempt = data.get(user_key(payload.email), {}).get(payload.skill)
    if attempt is None or attempt["score"] is not None:
        return error("امکان ثبت دوباره‌ی این آزمون وجود ندارد.", 409)
    total = len(QUESTIONS[payload.skill])
    if len(payload.answers) != total:
        return error("به همه‌ی پرسش‌ها پاسخ بده.")
    # answers[i] شماره‌ی گزینه‌ی انتخابی برای سؤال i است
    key = attempt.pop("key")
    marks = [a == k for a, k in zip(payload.answers, key)]
    attempt["score"] = round(sum(marks) / total * 100)
    topics = {}
    for i, name in enumerate(TOPICS[payload.skill]):
        picked = marks[i::3]
        topics[name] = round(sum(picked) / len(picked) * 100)
    attempt["topics"] = topics
    save_attempts(data)
    return {"ok": True, "skill": payload.skill, "score": attempt["score"], "topics": topics, "key": key}

class InterestPayload(BaseModel):
    email: str
    answers: list[int]

@app.get("/api/interests/questions")
async def interest_questions():
    return {"questions": [text for _, text in INTERESTS]}

@app.post("/api/interests")
async def save_interests(payload: InterestPayload):
    if len(payload.answers) != len(INTERESTS) or any(a not in (0, 1, 2, 3) for a in payload.answers):
        return error("به همه‌ی جمله‌ها پاسخ بده.")
    scores, reasons = {}, {}
    for (skill, text), value in zip(INTERESTS, payload.answers):
        scores[skill] = scores.get(skill, 0) + value
        if value > reasons.get(skill, (0, ""))[0]:
            reasons[skill] = (value, text)
    ranked = sorted(reasons, key=lambda name: scores[name], reverse=True)[:3]
    top = [{"skill": name, "percent": round(scores[name] / 15 * 100), "reason": reasons[name][1]} for name in ranked]
    data = load_interests()
    data[user_key(payload.email)] = top
    db.save("interests", data)
    return {"ok": True, "top": top}
