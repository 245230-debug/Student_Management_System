
from flask import Flask, jsonify, request

app = Flask(__name__)

students = []

@app.route("/")
def home():
    return """
    <h1>Student Management System</h1>
    <p>Welcome to Student Management System</p>
    <a href="/students">View Students</a>
    """

@app.route("/students", methods=["GET", "POST"])
def manage_students():
    if request.method == "GET":
        return jsonify(students), 200

    data = request.get_json(silent=True) or {}

    student_id = data.get("id")
    name = data.get("name")
    mark = data.get("mark")

    if not isinstance(student_id, int) or isinstance(student_id, bool):
        return jsonify({"error": "Valid ID required"}), 400

    if not isinstance(name, str) or not name.strip():
        return jsonify({"error": "Valid name required"}), 400

    if not isinstance(mark, (int, float)) or isinstance(mark, bool) or not 0 <= mark <= 100:
        return jsonify({"error": "Mark must be between 0 and 100"}), 400

    if any(s["id"] == student_id for s in students):
        return jsonify({"error": "ID already exists"}), 400

    student = {"id": student_id, "name": name.strip(), "mark": mark}
    students.append(student)

    return jsonify(student), 201


@app.route("/students/<int:student_id>", methods=["PUT", "DELETE"])
def update_delete_student(student_id):
    student = next((s for s in students if s["id"] == student_id), None)

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    if request.method == "DELETE":
        students.remove(student)
        return jsonify({"message": "Student deleted"}), 200

    data = request.get_json(silent=True) or {}
    name = data.get("name", student["name"])
    mark = data.get("mark", student["mark"])

    if not isinstance(name, str) or not name.strip():
        return jsonify({"error": "Valid name required"}), 400

    if not isinstance(mark, (int, float)) or isinstance(mark, bool) or not 0 <= mark <= 100:
        return jsonify({"error": "Invalid mark"}), 400

    student["name"] = name.strip()
    student["mark"] = mark

    return jsonify(student), 200


if __name__ == "__main__":
    app.run(debug=True)
