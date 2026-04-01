from flask import Flask, jsonify, request

app = Flask(__name__)

# Sample in-memory "database"
students = [
    {"id": 1, "name": "Alice", "age": 20},
    {"id": 2, "name": "Bob", "age": 22}
]

# Home route
@app.route("/")
def home():
    return "Welcome to the Simple Backend!"

# Get all students
@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)
print("Hello, World!")

# Add a new student
@app.route("/students", methods=["POST"])
def add_student():
    new_student = request.get_json()
    new_student["id"] = len(students) + 1
    students.append(new_student)
    return jsonify(new_student), 201

# Get a student by ID
@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    student = next((s for s in students if s["id"] == student_id), None)
    if student:
        return jsonify(student)
    return jsonify({"error": "Student not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)