from flask import Flask, jsonify, request
import models

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():

    return jsonify({
        "message": "Student Reporting API is running!"
    })

@app.route("/api/students", methods=["GET"])
def get_students():

    students = models.get_all_students()

    return jsonify(students), 200


@app.route("/api/students/<int:student_id>", methods=["GET"])
def get_student(student_id):

    student = models.get_student_by_id(student_id)

    if student is None:
        return jsonify({
            "error": "Student not found"
        }), 404

    return jsonify(student), 200

    

if __name__ == "__main__":
    app.run(debug=True)