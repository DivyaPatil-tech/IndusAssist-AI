
const askButton = document.getElementById("ask-button");
const questionInput = document.getElementById("question-input");
const chatMessages = document.getElementById("chat-messages");
const manualList = document.getElementById("manual-list");
const manualsToggle = document.getElementById("manuals-toggle");
const manualsContent = document.getElementById("manuals-content");
const manualCount = document.getElementById("manual-count");
const manualArrow = document.getElementById("manual-arrow");

// Load uploaded manuals from FastAPI
async function loadManuals() {
    try {
        const response = await fetch("http://127.0.0.1:8000/api/manuals");

        if (!response.ok) {
            throw new Error("Unable to load manuals.");
        }

        const data = await response.json();

        manualsContent.hidden = true;
        manualArrow.textContent = "▼";

        const total = data.manuals ? data.manuals.length : 0;

        manualCount.textContent = total === 1
            ? "1 Manual"
            : `${total} Manuals`;


        manualList.innerHTML = "";

        if (!data.manuals || data.manuals.length === 0) {
            manualList.innerHTML = "<li>No manuals uploaded yet.</li>";
            return;
        }

        data.manuals.forEach(manual => {
            const li = document.createElement("li");

            li.textContent = typeof manual === "string"
                ? manual
                : manual.filename || manual.name;

            manualList.appendChild(li);
        });

    } catch (error) {
        manualList.innerHTML = "<li>Unable to load manuals.</li>";
        console.error(error);
    }
}

// Expand or collapse uploaded manuals
manualsToggle.addEventListener("click", function () {
    manualsContent.hidden = !manualsContent.hidden;

    manualArrow.textContent = manualsContent.hidden ? "▼" : "▲";
});

askButton.addEventListener("click", async function () {

    const question = questionInput.value.trim();

    // Check empty question
    if (!question) {
        alert("Please enter your question.");
        return;
    }

    // Display user question
    const userMessage = document.createElement("div");
    userMessage.className = "user-message";
    userMessage.textContent = question;
    chatMessages.appendChild(userMessage);

    // Clear input
    questionInput.value = "";

    // Show animated AI loading message
const loadingMessage = document.createElement("div");

loadingMessage.className = "ai-message loading-message";

loadingMessage.innerHTML = `
    <div class="thinking-indicator">
        <strong>⚙ IndusAssist AI</strong>
        <p>Analyzing industrial manuals</p>
        <div class="thinking-dots">
            <span></span>
            <span></span>
            <span></span>
        </div>
    </div>
`;

chatMessages.appendChild(loadingMessage);

    askButton.disabled = true;
    askButton.textContent = "Processing...";

    try {

        // Send question to FastAPI
        const response = await fetch("http://127.0.0.1:8000/api/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Something went wrong.");
        }

        // Display AI answer in a separate section
        const answerSection = document.createElement("div");
        answerSection.className = "answer-content";
        answerSection.innerHTML = marked.parse(data.answer);

        // Create a separate sources section
        const sourcesSection = document.createElement("div");
        sourcesSection.className = "sources-section";

        if (data.sources && data.sources.length > 0) {

            const sourceTitle = document.createElement("h4");
            sourceTitle.textContent = "📚 Source References";

            sourcesSection.appendChild(sourceTitle);

            data.sources.forEach(source => {

                const sourceItem = document.createElement("p");

                sourceItem.textContent =
                    `${source.document} - Page ${source.page}`;

                sourcesSection.appendChild(sourceItem);

            });
        }

        // Display both sections
        loadingMessage.innerHTML = "";
        loadingMessage.appendChild(answerSection);
        loadingMessage.appendChild(sourcesSection);

    } catch (error) {

        loadingMessage.textContent =
            "Error: " + error.message;

    } finally {

        askButton.disabled = false;
        askButton.textContent = "Ask IndusAssist";

        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

});

// PDF Upload Functionality

const pdfUpload = document.getElementById("pdf-upload");
const uploadButton = document.getElementById("upload-button");
const uploadStatus = document.getElementById("upload-status");

uploadButton.addEventListener("click", async function () {

    const file = pdfUpload.files[0];

    if (!file) {
        uploadStatus.textContent = "Please select a PDF file.";
        return;
    }

    if (!file.name.toLowerCase().endsWith(".pdf")) {
        uploadStatus.textContent = "Only PDF files are allowed.";
        return;
    }

    const formData = new FormData();
    formData.append("file", file);

    uploadButton.disabled = true;
    uploadButton.textContent = "Uploading...";
    uploadStatus.textContent = "Please wait. Processing your manual...";

    try {
        const response = await fetch("http://127.0.0.1:8000/api/upload", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "PDF upload failed.");
        }

        uploadStatus.textContent =
            data.message || "PDF uploaded and processed successfully.";

        pdfUpload.value = "";

        await loadManuals();

    } catch (error) {
        uploadStatus.textContent = "Error: " + error.message;

    } finally {
        uploadButton.disabled = false;
        uploadButton.textContent = "Upload PDF";
    }
});

//Load manuals when the page opens

loadManuals();

