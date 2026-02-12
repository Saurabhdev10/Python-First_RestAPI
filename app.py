from flask import Flask, request, jsonify
from flask_mysqldb import MySQL
from flask_cors import CORS
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

CORS(app)

mysql = MySQL(app)

# ------------------------
# CREATE Employee
# ------------------------
@app.route('/employees', methods=['POST'])
def create_employee():
    data = request.get_json()
    name = data['name']
    email = data['email']
    department = data['department']
    salary = data['salary']

    cur = mysql.connection.cursor()
    cur.execute(
        "INSERT INTO employees (name, email, department, salary) VALUES (%s, %s, %s, %s)",
        (name, email, department, salary)
    )
    mysql.connection.commit()
    cur.close()

    return jsonify({"message": "Employee created successfully"}), 201


# ------------------------
# GET All Employees
# ------------------------
@app.route('/employees', methods=['GET'])
def get_employees():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM employees")
    rows = cur.fetchall()
    cur.close()

    employees = []
    for row in rows:
        employees.append({
            "id": row[0],
            "name": row[1],
            "email": row[2],
            "department": row[3],
            "salary": float(row[4])
        })

    return jsonify(employees)


# ------------------------
# GET Single Employee
# ------------------------
@app.route('/employees/<int:id>', methods=['GET'])
def get_employee(id):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM employees WHERE id=%s", (id,))
    row = cur.fetchone()
    cur.close()

    if row:
        employee = {
            "id": row[0],
            "name": row[1],
            "email": row[2],
            "department": row[3],
            "salary": float(row[4])
        }
        return jsonify(employee)
    else:
        return jsonify({"message": "Employee not found"}), 404


# ------------------------
# UPDATE Employee
# ------------------------
@app.route('/employees/<int:id>', methods=['PUT'])
def update_employee(id):
    data = request.get_json()
    name = data['name']
    email = data['email']
    department = data['department']
    salary = data['salary']

    cur = mysql.connection.cursor()
    cur.execute("""
        UPDATE employees 
        SET name=%s, email=%s, department=%s, salary=%s 
        WHERE id=%s
    """, (name, email, department, salary, id))
    mysql.connection.commit()
    cur.close()

    return jsonify({"message": "Employee updated successfully"})


# ------------------------
# DELETE Employee
# ------------------------
@app.route('/employees/<int:id>', methods=['DELETE'])
def delete_employee(id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM employees WHERE id=%s", (id,))
    mysql.connection.commit()
    cur.close()

    return jsonify({"message": "Employee deleted successfully"})


if __name__ == '__main__':
    app.run(debug=True)
