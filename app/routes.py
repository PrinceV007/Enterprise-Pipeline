from flask import Blueprint, jsonify, request, render_template
from app.models import Employee, db

main = Blueprint('main', __name__)

@main.route('/')
def home():
    return jsonify({"message": "Welcome to the Enterprise Employee Management System!"})

@main.route('/ui')
def ui():
    return render_template('index.html')

@main.route('/health')
def health():
    return jsonify({"status": "healthy", "code": 200})

# Get all employees
@main.route('/employees', methods=['GET'])
def get_employees():
    employees = Employee.query.all()
    return jsonify([emp.to_dict() for emp in employees])

# Add a new employee
@main.route('/employees', methods=['POST'])
def add_employee():
    data = request.get_json()
    new_emp = Employee(name=data['name'], role=data['role'], salary=data['salary'])
    db.session.add(new_emp)
    db.session.commit()
    return jsonify({"message": "Employee added successfully!"}), 201

# Update employee
@main.route('/employees/<int:id>', methods=['PUT'])
def update_employee(id):
    emp = Employee.query.get_or_404(id)
    data = request.get_json()
    emp.name = data.get('name', emp.name)
    emp.role = data.get('role', emp.role)
    emp.salary = data.get('salary', emp.salary)
    db.session.commit()
    return jsonify({"message": "Employee updated successfully!"})

# Delete employee
@main.route('/employees/<int:id>', methods=['DELETE'])
def delete_employee(id):
    emp = Employee.query.get_or_404(id)
    db.session.delete(emp)
    db.session.commit()
    return jsonify({"message": "Employee deleted successfully!"})
