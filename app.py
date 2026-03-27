from fastapi import FastAPI, Request, Form, UploadFile, File
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import sqlite3, shutil, os

from model import detect_objects
from utils import draw_boxes

app = FastAPI()

# folders
os.makedirs("temp", exist_ok=True)
os.makedirs("output", exist_ok=True)

# static
app.mount("/static", StaticFiles(directory="static"), name="static")
app.mount("/output", StaticFiles(directory="output"), name="output")

templates = Jinja2Templates(directory="templates")


# ---------------- DATABASE FUNCTION ----------------
def check_user(username, password):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    user = cursor.fetchone()

    conn.close()
    return user


# ---------------- LOGIN ----------------
@app.get("/", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})


@app.post("/login")
def login(request: Request, username: str = Form(...), password: str = Form(...)):
    user = check_user(username, password)

    if user:
        response = RedirectResponse("/home", status_code=302)
        response.set_cookie(key="user", value=username)
        return response

    return templates.TemplateResponse("login.html", {
        "request": request,
        "error": "Invalid username or password"
    })


# ---------------- HOME ----------------
@app.get("/home", response_class=HTMLResponse)
def home(request: Request):
    if not request.cookies.get("user"):
        return RedirectResponse("/")
    return templates.TemplateResponse("index.html", {"request": request})


# ---------------- SEARCH ----------------
@app.post("/search", response_class=HTMLResponse)
async def search(
    request: Request,
    file: UploadFile = File(...),
    prompt: str = Form(...)
):
    file_path = f"temp/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    boxes, phrases = detect_objects(file_path, prompt)
    output_path = draw_boxes(file_path, boxes, phrases)

    return templates.TemplateResponse("index.html", {
        "request": request,
        "image": f"/{output_path}",
        "labels": phrases
    })

 