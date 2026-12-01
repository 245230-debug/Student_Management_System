
from typing import Any

students: list[dict[str, Any]] = []

MIN_MARK = 0
MAX_MARK = 100


def add_student(student_id: int, name: str, mark: float) -> dict:
    """Add a new student record."""
    if any(s["id"] == student_id for s in students):
        raise ValueError("Student ID already exists")

    if not isinstance(name, str) or not name.strip():
        raise ValueError("Valid name required")

    if not isinstance(mark, (int, float)) or isinstance(mark, bool) or not MIN_MARK <= mark <= MAX_MARK:
        raise ValueError("Mark must be between 0 and 100")

    student = {
        "id": student_id,
        "name": name.strip(),
        "mark": mark
    }

    students.append(student)
    return student


def get_students() -> list[dict]:
    """Return all student records."""
    return students


def update_student(student_id: int, data: dict) -> dict:
    """Update an existing student record."""
    student = next((s for s in students if s["id"] == student_id), None)

    if student is None:
        raise LookupError("Student not found")

    name = data.get("name", student["name"])
    mark = data.get("mark", student["mark"])

    if not isinstance(name, str) or not name.strip():
        raise ValueError("Valid name required")

    if not isinstance(mark, (int, float)) or isinstance(mark, bool) or not MIN_MARK <= mark <= MAX_MARK:
        raise ValueError("Mark must be between 0 and 100")

    student["name"] = name.strip()
    student["mark"] = mark

    return student


def delete_student(student_id: int) -> None:
    """Delete a student record."""
    student = next((s for s in students if s["id"] == student_id), None)

    if student is None:
        raise LookupError("Student not found")

    students.remove(student)
