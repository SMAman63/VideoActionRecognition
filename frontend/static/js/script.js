const dropZone = document.getElementById('drop-zone');
const fileInput = document.getElementById('file-input');
const analyzeBtn = document.getElementById('analyze-btn');
const filenameDisplay = document.getElementById('filename');
const fileInfo = document.getElementById('file-info');
const resultVideo = document.getElementById('result-video');
const monitorText = document.querySelector('.monitor-text');
const monitor = document.getElementById('monitor');
const loader = document.getElementById('loader');
const resultsDiv = document.getElementById('results');
const statusText = document.getElementById('status-text');

let selectedFile = null;

// Drag & Drop Handlers
dropZone.addEventListener('click', () => fileInput.click());

['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
    dropZone.addEventListener(eventName, preventDefaults, false);
});

function preventDefaults(e) {
    e.preventDefault();
    e.stopPropagation();
}

['dragenter', 'dragover'].forEach(eventName => {
    dropZone.addEventListener(eventName, () => dropZone.classList.add('dragover'), false);
});

['dragleave', 'drop'].forEach(eventName => {
    dropZone.addEventListener(eventName, () => dropZone.classList.remove('dragover'), false);
});

dropZone.addEventListener('drop', handleDrop, false);

function handleDrop(e) {
    const dt = e.dataTransfer;
    const files = dt.files;
    handleFiles(files);
}

fileInput.addEventListener('change', function() {
    handleFiles(this.files);
});

function handleFiles(files) {
    if (files.length > 0) {
        selectedFile = files[0];
        
        // Update UI
        filenameDisplay.textContent = `> ${selectedFile.name}`;
        fileInfo.style.display = 'block';
        analyzeBtn.textContent = "INITIATE SCAN";
        analyzeBtn.style.display = 'inline-block';
        analyzeBtn.style.background = 'rgba(0, 243, 255, 0.1)';
        
        // Preview Video
        const url = URL.createObjectURL(selectedFile);
        resultVideo.src = url;
        resultVideo.style.display = 'block';
        monitorText.style.display = 'none';
        
        // Reset Results
        resultsDiv.style.display = 'none';
        statusText.textContent = "READY";
        statusText.style.color = "#00ff9d";
    }
}

analyzeBtn.addEventListener('click', () => {
    if (!selectedFile) return;
    
    // UI State: Processing
    monitor.classList.add('scanning');
    loader.style.display = 'block';
    resultsDiv.style.display = 'none';
    statusText.textContent = "PROCESSING DATA STREAM...";
    statusText.style.color = "#00f3ff";
    analyzeBtn.disabled = true;
    analyzeBtn.textContent = "SCANNING...";
    
    // Play video during scan
    resultVideo.play();
    
    // Send to Backend
    const formData = new FormData();
    formData.append('video', selectedFile);
    
    fetch('/predict', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        // UI State: Done
        monitor.classList.remove('scanning');
        loader.style.display = 'none';
        analyzeBtn.disabled = false;
        analyzeBtn.textContent = "INITIATE SCAN";
        
        if (data.error) {
            statusText.textContent = "ERROR";
            statusText.style.color = "var(--error-color)";
            alert(data.error);
        } else {
            statusText.textContent = "SCAN COMPLETE";
            statusText.style.color = "#00ff9d";
            showResults(data);
        }
    })
    .catch(error => {
        console.error('Error:', error);
        monitor.classList.remove('scanning');
        loader.style.display = 'none';
        analyzeBtn.disabled = false;
        analyzeBtn.textContent = "INITIATE SCAN";
        statusText.textContent = "CONNECTION FAILED";
        statusText.style.color = "var(--error-color)";
    });
});

function showResults(data) {
    resultsDiv.style.display = 'block';
    
    document.getElementById('action-result').textContent = data.class.toUpperCase();
    
    const confidencePct = (data.confidence * 100).toFixed(1) + '%';
    document.getElementById('confidence-result').textContent = confidencePct;
    document.getElementById('confidence-bar').style.width = confidencePct;
    
    // Top Predictions
    const sortedPreds = Object.entries(data.predictions)
        .sort(([,a], [,b]) => b - a)
        .slice(0, 3);
        
    const list = document.getElementById('top-predictions-list');
    list.innerHTML = '';
    
    sortedPreds.forEach(([cls, conf]) => {
        if (cls === data.class) return; // Skip top 1 as it's already shown
        
        const row = document.createElement('div');
        row.className = 'data-row';
        row.style.fontSize = '0.8rem';
        row.innerHTML = `
            <span class="label" style="opacity:0.7">${cls}</span>
            <span class="value" style="font-weight:normal; opacity:0.7">${(conf * 100).toFixed(1)}%</span>
        `;
        list.appendChild(row);
    });
}
