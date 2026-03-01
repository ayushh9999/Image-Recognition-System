/**
 * Image Recognition System — Front-end logic
 *
 * Handles drag & drop, file selection, upload via fetch(),
 * and rendering the prediction result.
 */

document.addEventListener("DOMContentLoaded", () => {
    const uploadArea      = document.getElementById("upload-area");
    const fileInput       = document.getElementById("file-input");
    const resultsSection  = document.getElementById("results-section");
    const previewImage    = document.getElementById("preview-image");
    const resultSummary   = document.getElementById("result-summary");
    const resultConfidence = document.getElementById("result-confidence");
    const inferenceTime   = document.getElementById("inference-time");
    const loading         = document.getElementById("loading");
    const errorMsg        = document.getElementById("error-msg");
    const errorText       = document.getElementById("error-text");
    const uploadAnother   = document.getElementById("upload-another");

    // Click to open file picker
    uploadArea.addEventListener("click", () => fileInput.click());
    fileInput.addEventListener("change", (e) => {
        if (e.target.files.length) handleFile(e.target.files[0]);
    });

    // Drag & drop
    uploadArea.addEventListener("dragover", (e) => {
        e.preventDefault();
        uploadArea.classList.add("border-indigo-500", "bg-indigo-500/10");
    });

    uploadArea.addEventListener("dragleave", () => {
        uploadArea.classList.remove("border-indigo-500", "bg-indigo-500/10");
    });

    uploadArea.addEventListener("drop", (e) => {
        e.preventDefault();
        uploadArea.classList.remove("border-indigo-500", "bg-indigo-500/10");
        if (e.dataTransfer.files.length) handleFile(e.dataTransfer.files[0]);
    });

    // Upload another
    uploadAnother.addEventListener("click", resetUI);

    // Handle file upload
    async function handleFile(file) {
        const allowed = ["image/png", "image/jpeg", "image/gif", "image/bmp", "image/webp"];
        if (!allowed.includes(file.type)) {
            showError("Unsupported file type. Please upload a PNG, JPG, GIF, BMP, or WEBP image.");
            return;
        }
        if (file.size > 16 * 1024 * 1024) {
            showError("File is too large. Maximum size is 16 MB.");
            return;
        }

        hideError();
        uploadArea.classList.add("hidden");
        resultsSection.classList.add("hidden");
        loading.classList.remove("hidden");

        previewImage.src = URL.createObjectURL(file);

        const formData = new FormData();
        formData.append("file", file);

        try {
            const res = await fetch("/predict", { method: "POST", body: formData });
            const data = await res.json();
            if (!data.success) throw new Error(data.error || "Prediction failed.");
            renderPredictions(data);
        } catch (err) {
            showError(err.message || "Something went wrong. Please try again.");
            uploadArea.classList.remove("hidden");
        } finally {
            loading.classList.add("hidden");
        }
    }

    function renderPredictions(data) {
        resultSummary.textContent = data.summary;
        resultConfidence.textContent = `${data.confidence}% confidence`;
        inferenceTime.textContent = `Inference time: ${data.inference_time_ms} ms`;
        if (data.image_url) previewImage.src = data.image_url;
        resultsSection.classList.remove("hidden");
    }

    function resetUI() {
        resultsSection.classList.add("hidden");
        uploadArea.classList.remove("hidden");
        hideError();
        fileInput.value = "";
        resultSummary.textContent = "";
        resultConfidence.textContent = "";
    }

    function showError(msg) {
        errorText.textContent = msg;
        errorMsg.classList.remove("hidden");
    }

    function hideError() {
        errorMsg.classList.add("hidden");
    }
});
