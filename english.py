# آزمون تعیین سطح و نقشه‌ی زبان
import random
from fastapi import APIRouter
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from . import db

router = APIRouter()

# در هر سؤال گزینه‌ی اول درست است
TEST = [
    ('This ___ my laptop.', ['is', 'are', 'am', 'be']),
    ('We ___ two monitors.', ['have', 'has', 'having', 'is']),
    ('___ you write code?', ['Do', 'Does', 'Is', 'Are']),
    ('The file is ___ the folder.', ['in', 'at', 'to', 'of']),
    ('“Delete” means:', ['remove', 'copy', 'open', 'print']),
    ('He ___ on a website every day.', ['works', 'work', 'working', 'to work']),
    ('Choose the correct question:', ['Where is the button?', 'Where the button is?', 'Where button is?', 'Is where button?']),
    ('Read: “Save your work before you close.” What do you do first?', ['save', 'close', 'print', 'restart']),
    ('I ___ the update yesterday.', ['installed', 'install', 'have install', 'installing']),
    ('The new server is ___ than the old one.', ['faster', 'fast', 'fastest', 'more fast']),
    ('Please wait. The page ___.', ['is loading', 'loads yesterday', 'load', 'loaded tomorrow']),
    ('You ___ share your password with anyone.', ['shouldn’t', 'don’t have to', 'would', 'might']),
    ('“Download” is the opposite of:', ['upload', 'reload', 'install', 'search']),
    ('We are going to ___ a meeting on Monday.', ['have', 'make up', 'do with', 'be']),
    ('There isn’t ___ memory left.', ['much', 'many', 'few', 'a']),
    ('Read: “Restart is required after installation.” You must:', ['restart after installing', 'restart before installing', 'not restart', 'uninstall']),
    ('If the build fails, the team ___ an email.', ['will get', 'would got', 'getting', 'got will']),
    ('The bug ___ by a tester last week.', ['was found', 'found', 'has found', 'is finding']),
    ('I have been learning Python ___ March.', ['since', 'for', 'from', 'during']),
    ('The developer ___ code we reviewed is on leave.', ['whose', 'who', 'which', 'whom']),
    ('To “troubleshoot” a problem is to:', ['find and fix its cause', 'report it only', 'hide it', 'cause it']),
    ('She asked whether the data ___ backed up.', ['had been', 'has been being', 'be', 'were being been']),
    ('It’s worth ___ the documentation first.', ['reading', 'to read', 'read', 'for read']),
    ('Read: “The service will be unavailable from 2 to 4 a.m.” This announces:', ['planned downtime', 'a new feature', 'a price change', 'a security leak']),
    ('If we had written tests, this would not ___.', ['have happened', 'happen', 'had happened', 'happened']),
    ('The API, ___ was released in May, is already popular.', ['which', 'that', 'what', 'whom']),
    ('___ being tested twice, the app still crashed.', ['Despite', 'Although', 'However', 'Even though']),
    ('By Friday we ___ the migration.', ['will have completed', 'complete', 'have completed', 'are completing']),
    ('A “bottleneck” is a part that:', ['limits overall performance', 'stores backups', 'draws the interface', 'encrypts data']),
    ('I’d rather you ___ the change to production today.', ['didn’t push', 'don’t push', 'not push', 'won’t push']),
    ('The issue is likely ___ by a race condition.', ['to be caused', 'that causes', 'being cause', 'of causing']),
    ('Read: “Version 3 drops support for legacy clients.” So old clients:', ['may stop working', 'become faster', 'are upgraded free', 'are unaffected']),
    ('Not until the logs were checked ___ the error.', ['did we understand', 'we understood', 'we did understand', 'understood we']),
    ('Were the cache ___, latency would rise.', ['to be disabled', 'disabling', 'disabled to', 'be disabled']),
    ('“The design scales horizontally” means capacity grows by:', ['adding more machines', 'buying a wider screen', 'one faster CPU only', 'shrinking the data']),
    ('The proposal was rejected on the ___ that it was too risky.', ['grounds', 'floors', 'bases of', 'reason']),
    ('His explanation was deliberately ___, leaving room for doubt.', ['ambiguous', 'explicit', 'concise', 'thorough']),
    ('We need to ___ the technical debt before it grows.', ['address', 'attend', 'arrive', 'accuse']),
    ('Read: “The fix merely masks the symptom.” The writer thinks the fix:', ['does not solve the cause', 'is excellent', 'is too expensive', 'removes the bug']),
    ('The team, rather than ___ the deadline, reduced the scope.', ['extending', 'extended', 'to have extend', 'extends']),
]

GENERAL = [
    ["مبتدی", "الفبای جمله: to be، زمان حال، ۵۰۰ واژه‌ی پرکاربرد، خواندن متن‌های کوتاه", 8],
    ["متوسط", "زمان‌های گذشته و آینده، جمله‌های شرطی، خواندن راهنمای نرم‌افزارها", 8],
    ["پیشرفته", "خواندن مستندات بدون ترجمه، گوش دادن به آموزش‌ها، نوشتن گزارش خطا", 4],
]

SPECIAL = {
    "WordPress": "theme, plugin, permalink, hosting, backup",
    "UI/UX Design": "wireframe, usability, persona, contrast, user flow",
    "Front-end Development": "element, selector, responsive, event, component",
    "Back-end Development": "request, response, endpoint, authentication, query",
    "SEO": "keyword, ranking, backlink, crawl, indexing",
    "Game Development": "sprite, collision, frame rate, rigid body, asset",
}

class EnglishPayload(BaseModel):
    email: str
    answers: list[str]

def level_of(score):
    return 0 if score < 40 else 1 if score < 75 else 2

@router.get("/api/english")
async def english_info(email: str):
    questions = [{"text": text, "options": random.sample(options, len(options))} for text, options in TEST]
    return {"questions": questions, "general": GENERAL, "special": SPECIAL,
            "result": db.load("english").get(email.strip().lower())}

@router.post("/api/english")
async def english_submit(payload: EnglishPayload):
    if len(payload.answers) != len(TEST):
        return JSONResponse({"ok": False, "message": "به همه‌ی پرسش‌ها پاسخ بده."}, status_code=400)
    right = sum(answer == options[0] for answer, (_, options) in zip(payload.answers, TEST))
    score = round(right / len(TEST) * 100)
    result = {"score": score, "level": level_of(score)}
    data = db.load("english")
    data[payload.email.strip().lower()] = result
    db.save("english", data)
    return {"ok": True, "result": result}
