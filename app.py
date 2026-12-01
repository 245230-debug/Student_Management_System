
from flask import Flask, jsonify, request
import services

app = Flask(__name__)


@app.route("/")
def home():
    """Display the home page."""
    return """
    <h1>Student Management System</h1>
    <p>Welcome to Student Management System</p>
    <a href="/students">View Students</a>
    """


@app.route("/students", methods=["GET", "POST"])
def manage_students():
    """List or create student records."""
    if request.method == "GET":
        return jsonify(services.get_students()), 200

    data = request.get_json(silent=True) or {}
    student_id = data.get("id")
    name = data.get("name")
    mark = data.get("mark")

    if not isinstance(student_id, int) or isinstance(student_id, bool):
        return jsonify({"error": "Valid ID required"}), 400

    try:
        student = services.add_student(student_id, name, mark)
        return jsonify(student), 201
    except ValueError as error:
        return jsonify({"error": str(error)}), 400


@app.route("/students/<int:student_id>", methods=["PUT", "DELETE"])
def update_delete_student(student_id):
    """Update or delete student records."""
    try:
        if request.method == "DELETE":
            services.delete_student(student_id)
            return jsonify({"message": "Student deleted"}), 200

        data = request.get_json(silent=True) or {}
        student = services.update_student(student_id, data)
        return jsonify(student), 200

    except ValueError as error:
        return jsonify({"error": str(error)}), 400
    except LookupError as error:
        return jsonify({"error": str(error)}), 404


if __name__ == "__main__":
    app.run(debug=True)
