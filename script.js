document.addEventListener("DOMContentLoaded", function () {
    const hourlyCanvas = document.getElementById("hourlyChart");
    const monthlyCanvas = document.getElementById("monthlyChart");

    if (hourlyCanvas && typeof hourlyLabels !== "undefined") {
        new Chart(hourlyCanvas, {
            type: "line",
            data: {
                labels: hourlyLabels,
                datasets: [{
                    label: "Average Energy (kWh)",
                    data: hourlyValues,
                    borderColor: "#38bdf8",
                    backgroundColor: "rgba(56, 189, 248, 0.2)",
                    tension: 0.35,
                    fill: false
                }]
            },
            options: {
                responsive: true,
                scales: {
                    x: { title: { display: true, text: "Hour of Day" } },
                    y: { title: { display: true, text: "Energy (kWh)" } }
                }
            }
        });
    }

    if (monthlyCanvas && typeof monthlyLabels !== "undefined") {
        new Chart(monthlyCanvas, {
            type: "bar",
            data: {
                labels: monthlyLabels,
                datasets: [{
                    label: "Total Energy (kWh)",
                    data: monthlyValues,
                    backgroundColor: "#7dd3fc"
                }]
            },
            options: {
                responsive: true,
                scales: {
                    x: { title: { display: true, text: "Month" } },
                    y: { title: { display: true, text: "Energy (kWh)" } }
                }
            }
        });
    }
});