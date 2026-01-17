from utils.file_handler import load_students, save_students, search_students

# ---------------- Get All Students ----------------
def get_all_students():
    return load_students()

# ---------------- Search Students ----------------
def search_students_service(query: str | None):
    return search_students(query)

# ---------------- Get Student By ID ----------------
def get_student_by_id(sid: int):
    students = load_students()
    for s in students:
        if s["id"] == sid:
            return s
    return None

# ---------------- Add Student ----------------
def add_student_service(student: dict):
    students = load_students()
    students.append(student)
    save_students(students)

# ---------------- Update Student ----------------
def update_student_service(sid: int, new_data: dict):
    students = load_students()
    for s in students:
        if s["id"] == sid:
            s.update(new_data)
            save_students(students)
            return True
    return False

# ---------------- Delete Student ----------------
def delete_student_service(sid: int):
    students = [s for s in load_students() if s["id"] != sid]
    save_students(students)
