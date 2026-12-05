const token = localStorage.getItem("token");

function getUsers() {
    fetch('/api/users', {
        headers: { 'Authorization': token }
    }).then(res => res.json())
      .then(data => console.log(data));
}

function getAnalytics() {
    const ctx = document.getElementById('chart');

    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['Workers', 'Employees'],
            datasets: [{
                label: 'Plant Data',
                data: [12, 5]
            }]
        }
    });
}

function safetyAlerts() {
    alert("Safety alerts triggered");
}