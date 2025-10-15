let jobId = null;
let selectedPoints = [];
let canvas, ctx;
let frameImage = null;
let frameWidth, frameHeight;
let canvasScale = 1;

const uploadArea = document.getElementById('uploadArea');
const videoInput = document.getElementById('videoInput');
const fileInfo = document.getElementById('fileInfo');
const fileName = document.getElementById('fileName');
const uploadSection = document.getElementById('uploadSection');
const pointSelectionSection = document.getElementById('pointSelectionSection');
const processingSection = document.getElementById('processingSection');
const resultsSection = document.getElementById('resultsSection');
const resetPointsBtn = document.getElementById('resetPoints');
const startProcessingBtn = document.getElementById('startProcessing');
const downloadVideoBtn = document.getElementById('downloadVideo');
const processAnotherBtn = document.getElementById('processAnother');

uploadArea.addEventListener('click', () => videoInput.click());

uploadArea.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadArea.classList.add('drag-over');
});

uploadArea.addEventListener('dragleave', () => {
    uploadArea.classList.remove('drag-over');
});

uploadArea.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadArea.classList.remove('drag-over');
    const files = e.dataTransfer.files;
    if (files.length > 0) {
        handleFileSelect(files[0]);
    }
});

videoInput.addEventListener('change', (e) => {
    if (e.target.files.length > 0) {
        handleFileSelect(e.target.files[0]);
    }
});

async function handleFileSelect(file) {
    fileName.textContent = file.name;
    fileInfo.style.display = 'block';

    const formData = new FormData();
    formData.append('video', file);

    try {
        uploadArea.innerHTML = '<div class="spinner"></div><p>Uploading video...</p>';
        
        const response = await fetch('/upload', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (response.ok) {
            jobId = data.job_id;
            frameWidth = data.width;
            frameHeight = data.height;
            frameImage = 'data:image/jpeg;base64,' + data.frame;
            
            showPointSelection();
        } else {
            alert('Error: ' + data.error);
            resetUploadArea();
        }
    } catch (error) {
        alert('Upload failed: ' + error.message);
        resetUploadArea();
    }
}

function resetUploadArea() {
    uploadArea.innerHTML = `
        <svg class="upload-icon" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12" />
        </svg>
        <h3>Drop video file here or click to browse</h3>
        <p>Supported formats: MP4, AVI, MOV, MKV</p>
    `;
}

function showPointSelection() {
    uploadSection.style.display = 'none';
    pointSelectionSection.style.display = 'block';
    
    canvas = document.getElementById('videoCanvas');
    ctx = canvas.getContext('2d');
    
    const img = new Image();
    img.onload = function() {
        const maxWidth = 900;
        const scale = Math.min(1, maxWidth / frameWidth);
        canvasScale = scale;
        
        canvas.width = frameWidth * scale;
        canvas.height = frameHeight * scale;
        
        ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
    };
    img.src = frameImage;
    
    canvas.addEventListener('click', handleCanvasClick);
}

function handleCanvasClick(e) {
    if (selectedPoints.length >= 2) return;
    
    const rect = canvas.getBoundingClientRect();
    const x = (e.clientX - rect.left) / canvasScale;
    const y = (e.clientY - rect.top) / canvasScale;
    
    selectedPoints.push({ x: Math.round(x), y: Math.round(y) });
    
    redrawCanvas();
    
    if (selectedPoints.length === 2) {
        startProcessingBtn.disabled = false;
    }
}

function redrawCanvas() {
    const img = new Image();
    img.onload = function() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
        
        selectedPoints.forEach((point, index) => {
            ctx.fillStyle = '#00ff00';
            ctx.beginPath();
            ctx.arc(point.x * canvasScale, point.y * canvasScale, 8, 0, 2 * Math.PI);
            ctx.fill();
            
            ctx.fillStyle = '#ffffff';
            ctx.font = 'bold 16px Arial';
            ctx.fillText((index + 1).toString(), point.x * canvasScale - 5, point.y * canvasScale + 5);
        });
        
        if (selectedPoints.length === 2) {
            ctx.strokeStyle = '#ff0000';
            ctx.lineWidth = 4;
            ctx.beginPath();
            ctx.moveTo(selectedPoints[0].x * canvasScale, selectedPoints[0].y * canvasScale);
            ctx.lineTo(selectedPoints[1].x * canvasScale, selectedPoints[1].y * canvasScale);
            ctx.stroke();
            
            drawArrow(
                ctx,
                selectedPoints[0].x * canvasScale,
                selectedPoints[0].y * canvasScale,
                selectedPoints[1].x * canvasScale,
                selectedPoints[1].y * canvasScale,
                '#0000ff'
            );
        }
    };
    img.src = frameImage;
}

function drawArrow(ctx, fromX, fromY, toX, toY, color) {
    const headlen = 20;
    const angle = Math.atan2(toY - fromY, toX - fromX);
    
    ctx.strokeStyle = color;
    ctx.fillStyle = color;
    ctx.lineWidth = 4;
    
    ctx.beginPath();
    ctx.moveTo(fromX, fromY);
    ctx.lineTo(toX, toY);
    ctx.stroke();
    
    ctx.beginPath();
    ctx.moveTo(toX, toY);
    ctx.lineTo(toX - headlen * Math.cos(angle - Math.PI / 6), toY - headlen * Math.sin(angle - Math.PI / 6));
    ctx.lineTo(toX - headlen * Math.cos(angle + Math.PI / 6), toY - headlen * Math.sin(angle + Math.PI / 6));
    ctx.lineTo(toX, toY);
    ctx.fill();
}

resetPointsBtn.addEventListener('click', () => {
    selectedPoints = [];
    startProcessingBtn.disabled = true;
    redrawCanvas();
});

startProcessingBtn.addEventListener('click', async () => {
    pointSelectionSection.style.display = 'none';
    processingSection.style.display = 'block';
    
    try {
        const response = await fetch('/process', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                job_id: jobId,
                points: selectedPoints
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            pollStatus();
        } else {
            alert('Error: ' + data.error);
        }
    } catch (error) {
        alert('Processing failed: ' + error.message);
    }
});

async function pollStatus() {
    const interval = setInterval(async () => {
        try {
            const response = await fetch(`/status/${jobId}`);
            const status = await response.json();
            
            if (status.status === 'processing') {
                const progress = status.total > 0 ? (status.progress / status.total) * 100 : 0;
                document.getElementById('progressFill').style.width = progress + '%';
                document.getElementById('progressText').textContent = Math.round(progress) + '%';
            } else if (status.status === 'completed') {
                clearInterval(interval);
                showResults(status.results);
            } else if (status.status === 'error') {
                clearInterval(interval);
                alert('Processing error: ' + status.error);
            }
        } catch (error) {
            clearInterval(interval);
            alert('Status check failed: ' + error.message);
        }
    }, 1000);
}

function showResults(results) {
    processingSection.style.display = 'none';
    resultsSection.style.display = 'block';
    
    document.getElementById('entriesCount').textContent = results.entries;
    document.getElementById('exitsCount').textContent = results.exits;
    document.getElementById('netCount').textContent = results.net;
    
    const video = document.getElementById('resultVideo');
    video.src = `/video/${jobId}`;
}

downloadVideoBtn.addEventListener('click', () => {
    window.location.href = `/download/${jobId}`;
});

processAnotherBtn.addEventListener('click', () => {
    location.reload();
});


