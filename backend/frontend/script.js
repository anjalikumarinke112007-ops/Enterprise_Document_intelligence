const API_URL = "http://127.0.0.1:8000";

async function uploadPDF() {

    const file = document.getElementById("pdfFile").files[0];

    if (!file) {
        alert("Please select a PDF file");
        return;
    }

    const formData = new FormData();

    formData.append("file", file);

    const response = await fetch(
        `${API_URL}/upload`,
        {
            method: "POST",
            body: formData
        }
    );

    const data = await response.json();

    document.getElementById("filename").value = data.filename;

    alert("PDF Uploaded Successfully");
}



    async function askQuestion() {
    try {
        const filename = document.getElementById("filename").value;
        const question = document.getElementById("question").value;

        document.getElementById("result").innerText = "🤖 Thinking...";

        const response = await fetch(
            `http://127.0.0.1:8000/ask-pdf?filename=${filename}&question=${question}`
        );

        const data = await response.json();

        console.log(data);

        document.getElementById("result").innerText =
            JSON.stringify(data, null, 2);

    } catch (error) {
        document.getElementById("result").innerText =
            "Error: " + error.message;
    }
}

async function getSummary() {

    const filename = document.getElementById("filename").value;

    document.getElementById("result").innerText =
        "📄 Generating Summary...";

    const response = await fetch(
        `${API_URL}/summary?filename=${filename}`
    );

    const data = await response.json();

    document.getElementById("result").innerText =
        data.summary;
}
function downloadSummary() {
    const filename = document.getElementById("filename").value;

    window.open(
        `http://127.0.0.1:8000/download-summary?filename=${filename}`
    );
}