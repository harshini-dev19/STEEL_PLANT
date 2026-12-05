const token = localStorage.getItem("token");

function approveAttendance() {
    fetch('/api/attendance/approve', {
        method: 'POST',
        headers: { 'Authorization': token }
    }).then(res => res.json())
      .then(data => alert(data.message));
}

function assignTask() {
    fetch('/api/tasks/create', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'Authorization': token
        },
        body: JSON.stringify({
            description: "New Task",
            assignedTo: "worker_id"
        })
    }).then(res => res.json())
      .then(data => alert("Task Assigned"));
}

function getWorkers() {
    fetch('/api/users/workers', {
        headers: { 'Authorization': token }
    }).then(res => res.json())
      .then(data => console.log(data));
}

function updateInventory() {
    alert("Inventory Updated");
}