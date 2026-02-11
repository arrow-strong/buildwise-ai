console.log("JS LOADED");

document.addEventListener("DOMContentLoaded", function () {
    const button = document.getElementById("analyzeBtn");

    button.addEventListener("click", async function () {
        const area = document.getElementById("area").value;
        const floors = document.getElementById("floors").value;
        const resultDiv = document.getElementById("result");

        if (!area || !floors) {
            resultDiv.innerHTML = "Please enter both area and floors.";
            return;
        }

        resultDiv.innerHTML = "Analyzing project... ⏳";

        try {
            const response = await fetch("/analyze", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    area: parseInt(area),
                    floors: parseInt(floors)
                })
            });

            const data = await response.json();

            if (data.error) {
                resultDiv.innerHTML = "Error: " + data.error;
                return;
            }

            resultDiv.innerHTML = `
                <h3>Workers</h3>
                <pre>${JSON.stringify(data.workers, null, 2)}</pre>

                <h3>Cost</h3>
                <pre>${JSON.stringify(data.cost, null, 2)}</pre>

                <h3>AI Analysis</h3>
                <p>${data.ai_analysis}</p>
            `;

        } catch (error) {
            console.error(error);
            resultDiv.innerHTML = "Something went wrong. Check console.";
        }
    });
});
