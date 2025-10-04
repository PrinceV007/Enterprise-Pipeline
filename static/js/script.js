const baseUrl = window.location.origin;

async function loadEmployees() {
    const res = await fetch(`${baseUrl}/employees`);
    const data = await res.json();
    const table = document.getElementById('employeeTable');
    table.innerHTML = '';

    data.forEach(emp => {
        table.innerHTML += `
            <tr>
                <td>${emp.id}</td>
                <td>${emp.name}</td>
                <td>${emp.role}</td>
                <td>${emp.salary}</td>
                <td>
                    <button class="btn btn-sm btn-warning me-2" onclick="editEmployee(${emp.id}, '${emp.name}', '${emp.role}', ${emp.salary})">Edit</button>
                    <button class="btn btn-sm btn-danger" onclick="deleteEmployee(${emp.id})">Delete</button>
                </td>
            </tr>`;
    });
}

async function addOrUpdateEmployee() {
    const id = document.getElementById('empId').value;
    const name = document.getElementById('name').value;
    const role = document.getElementById('role').value;
    const salary = document.getElementById('salary').value;

    if (!name || !role || !salary) {
        alert("Please fill all fields!");
        return;
    }

    const method = id ? 'PUT' : 'POST';
    const url = id ? `${baseUrl}/employees/${id}` : `${baseUrl}/employees`;

    await fetch(url, {
        method: method,
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ name, role, salary })
    });

    clearForm();
    loadEmployees();
}

function editEmployee(id, name, role, salary) {
    document.getElementById('empId').value = id;
    document.getElementById('name').value = name;
    document.getElementById('role').value = role;
    document.getElementById('salary').value = salary;
}

async function deleteEmployee(id) {
    await fetch(`${baseUrl}/employees/${id}`, { method: 'DELETE' });
    loadEmployees();
}

function clearForm() {
    document.getElementById('empId').value = '';
    document.getElementById('name').value = '';
    document.getElementById('role').value = '';
    document.getElementById('salary').value = '';
}

window.onload = loadEmployees;
