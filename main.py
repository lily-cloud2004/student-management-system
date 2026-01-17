from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from services.student_service import *


app = FastAPI()
templates = Jinja2Templates(directory="views")

# ---------------- View Students ----------------
@app.get("/")
def index(request: Request, q: str | None = None):
    students = search_students_service(q) if q else get_all_students()
    return templates.TemplateResponse("index.html", {
        "request": request,
        "students": students
    })


# @app.get("/")
# def index(request: Request, q: str = ""):
#     students = search_students(q)
#     return templates.TemplateResponse("index.html", {"request": request, "students": students})

# ---------------- Add Student ----------------
@app.get("/add")
def add_form(request: Request):
    return templates.TemplateResponse("add_student.html", {"request": request})

@app.post("/add")
def add_student(
    name: str = Form(...),
    age: int = Form(...),
    course: str = Form(...),
    major: str = Form(...)
):
    students = get_all_students()
    new_id = students[-1]["id"] + 1 if students else 1
    add_student_service({"id": new_id, "name": name, "age": age, "course": course, "major": major})
    return RedirectResponse("/", status_code=303)

# ---------------- Edit Student ----------------
@app.get("/edit/{sid}")
def edit_form(request: Request, sid: int):
    student = get_student_by_id(sid)
    if not student:
        return RedirectResponse("/", status_code=303)
    return templates.TemplateResponse("edit_student.html", {"request": request, "student": student})

@app.post("/edit/{sid}")
def edit_student(
    sid: int,
    name: str = Form(...),
    age: int = Form(...),
    course: str = Form(...),
    major: str = Form(...)
):
    update_student_service(sid, {"name": name, "age": age, "course": course,"major": major})
    return RedirectResponse("/", status_code=303)

# ---------------- Delete Student ----------------
@app.get("/delete/{sid}")
def delete_student(sid: int):
    delete_student_service(sid)
    return RedirectResponse("/", status_code=303)



