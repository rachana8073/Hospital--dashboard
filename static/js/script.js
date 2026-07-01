// ===============================
// Hospital Dashboard JavaScript
// ===============================

// Dark Mode
const darkBtn = document.getElementById("darkModeBtn");

if (darkBtn) {
    darkBtn.addEventListener("click", function () {
        document.body.classList.toggle("dark-mode");
    });
}

// Live Date & Time
function updateDateTime() {
    const now = new Date();

    const options = {
        weekday: "short",
        day: "numeric",
        month: "short",
        year: "numeric"
    };

    const date = now.toLocaleDateString("en-IN", options);
    const time = now.toLocaleTimeString("en-IN");

    const dateTime = document.getElementById("datetime");

    if (dateTime) {
        dateTime.innerHTML = `${date} | ${time}`;
    }
}

setInterval(updateDateTime, 1000);
updateDateTime();

// Dashboard Loaded
console.log("Hospital Dashboard Loaded Successfully");
// Patient Statistics Chart
const patientChart = document.getElementById('patientChart');

if(patientChart){
    new Chart(patientChart,{
        type:'bar',
        data:{
            labels:['Mon','Tue','Wed','Thu','Fri','Sat','Sun'],
            datasets:[{
                label:'Patients',
                data:[25,40,30,50,45,35,55]
            }]
        },
        options:{
            responsive:true
        }
    });
}

// Revenue Chart
const revenueChart = document.getElementById('revenueChart');

if(revenueChart){
    new Chart(revenueChart,{
        type:'doughnut',
        data:{
            labels:['Billing','Pharmacy','Lab'],
            datasets:[{
                data:[55,25,20]
            }]
        },
        options:{
            responsive:true
        }
    });
}