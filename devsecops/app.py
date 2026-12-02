
from flask import Flask, jsonify, request

app = Flask(__name__)

employees = {
    1: {
        "name": "John",
        "department": "DevOps"
    },
    2: {
        "name": "David",
        "department": "Engineering"
    }
}


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "application": "Employee Management API",
        "version": "1.0.0",
        "status": "running"
    }), 200


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy"
    }), 200


@app.route("/employees", methods=["GET"])
def get_employees():
    return jsonify(employees), 200


@app.route("/employees/<int:employee_id>", methods=["GET"])
def get_employee(employee_id):
    employee = employees.get(employee_id)

    if employee is None:
        return jsonify({
            "error": "Employee not found"
        }), 404

    return jsonify(employee), 200


def validate_employee(data):
    if not isinstance(data, dict):
        return False

    for field in ("name", "department"):
        value = data.get(field)

        if not isinstance(value, str) or not value.strip():
            return False

    return True


@app.route("/employees", methods=["POST"])
def create_employee():
    data = request.get_json(silent=True)

    if not validate_employee(data):
        return jsonify({
            "error": "Name and department are required"
        }), 400

    employee_id = max(employees.keys(), default=0) + 1

    employees[employee_id] = {
        "name": data["name"],
        "department": data["department"]
    }

    return jsonify({
        "message": "Employee created successfully",
        "employee_id": employee_id
    }), 201


@app.route("/employees/<int:employee_id>", methods=["PUT"])
def update_employee(employee_id):
    if employee_id not in employees:
        return jsonify({
            "error": "Employee not found"
        }), 404

    data = request.get_json(silent=True)

    if not validate_employee(data):
        return jsonify({
            "error": "Name and department are required"
        }), 400

    employees[employee_id] = {
        "name": data["name"],
        "department": data["department"]
    }

    return jsonify({
        "message": "Employee updated successfully"
    }), 200


@app.route("/employees/<int:employee_id>", methods=["DELETE"])
def delete_employee(employee_id):
    if employee_id not in employees:
        return jsonify({
            "error": "Employee not found"
        }), 404

    del employees[employee_id]

    return jsonify({
        "message": "Employee deleted successfully"
    }), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080, debug=False)
