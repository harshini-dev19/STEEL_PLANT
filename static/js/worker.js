const token = localStorage.getItem("token");

function markAttendance() {
    fetch('/api/attendance/mark', {
        method: 'POST',
        headers: { 'Authorization': token }
    })
    .then(res => res.json())
    .then(data => alert(data.message));
}

function getTasks() {
    fetch('/api/tasks/my', {
        headers: { 'Authorization': token }
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("output").innerHTML =
            JSON.stringify(data, null, 2);
    });
}

function uploadReport() {
    alert("File upload coming (backend ready)");
}

function getSalary() {
    fetch('/api/users/salary', {
        headers: { 'Authorization': token }
    })
    .then(res => res.json())
    .then(data => alert("Salary: ₹" + data.salary));
}