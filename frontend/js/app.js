const API_URL = "http://127.0.0.1:5000";

// 🔥 Park vehicle
function parkVehicle() {
    const vehicle = document.getElementById("vehicle").value;
    const type = document.getElementById("type").value;

    fetch(`${API_URL}/park`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            vehicleNumber: vehicle,
            userType: type
        })
    })
        .then(res => res.json())
        .then(data => {
            console.log(data);
            showMessage(data.message || data.error);
        })
        .catch(err => {
            console.error(err);
            showMessage("Error connecting to server");
        });
}


// 🔥 Exit vehicle
function exitVehicle() {
    const vehicle = document.getElementById("vehicle").value;

    fetch(`${API_URL}/exit`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            vehicleNumber: vehicle
        })
    })
        .then(res => res.json())
        .then(data => {
            console.log(data);
            showMessage(data.message || data.error);
        })
        .catch(err => {
            console.error(err);
            showMessage("Error connecting to server");
        });
}


// 🔥 Message handler
function showMessage(msg) {
    alert(msg);
}