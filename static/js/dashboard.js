const ctx = document.getElementById('myChart');

new Chart(ctx, {
    type: 'bar',
    data: {
        labels: ['Inventory', 'Finance', 'Safety', 'Employees'],
        datasets: [{
            label: 'Steel Plant Data',
            data: [120, 25000, 5, 45],
            borderWidth: 1
        }]
    },
    options: {
        responsive: true
    }
});