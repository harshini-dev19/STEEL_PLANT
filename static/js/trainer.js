const token = localStorage.getItem("token");

function uploadMaterial() {
    alert("Material Uploaded");
}

function assignCourse() {
    fetch('/api/training/assign', {
        method: 'POST',
        headers: { 'Authorization': token }
    }).then(res => res.json())
      .then(data => alert("Course Assigned"));
}

function trackProgress() {
    fetch('/api/training/progress', {
        headers: { 'Authorization': token }
    }).then(res => res.json())
      .then(data => console.log(data));
}