import json , os
FILE_PATH = "data/students.json"

def load_students():
    if not os.path.exists(FILE_PATH):
        return []
    with open(FILE_PATH, "r") as f:
        return json.load(f)

def save_students(students):
    os.makedirs(os.path.dirname(FILE_PATH), exist_ok=True)
    with open (FILE_PATH, "w") as f:
        json.dump(students, f, indent = 4)

def search_students(query: str):
    students = load_students()
    print("search function")
    if not query:
        return students

    query = query.strip().lower()

    return [
        s for s in students
        if query in s.get("name", "").strip().lower()
        or query in s.get("major", "").strip().lower()
        or query in s.get("course", "").strip().lower()
    ]
