document.getElementById('generate-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const topic = document.getElementById('topic').value;
    const generateBtn = document.getElementById('generate-btn');
    const btnLoader = document.getElementById('btn-loader');
    const progressContainer = document.getElementById('progress-container');
    const resultContainer = document.getElementById('result-container');
    const progressBar = document.getElementById('progress-bar');
    const logList = document.getElementById('log-list');
    const progressStatus = document.getElementById('progress-status');
    const resultVideo = document.getElementById('result-video');
    const downloadBtn = document.getElementById('download-btn');

    // Reset UI
    generateBtn.disabled = true;
    generateBtn.querySelector('span').innerText = 'Starting...';
    btnLoader.style.display = 'block';
    progressContainer.classList.remove('hidden');
    resultContainer.classList.add('hidden');
    logList.innerHTML = '';
    progressBar.style.width = '10%';
    
    try {
        const response = await fetch('/start_generation', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ topic })
        });
        
        const data = await response.json();
        
        if (data.error) {
            throw new Error(data.error);
        }
        
        const taskId = data.task_id;
        
        // Start SSE
        const eventSource = new EventSource(`/stream/${taskId}`);
        
        let progressStep = 10;
        
        eventSource.addEventListener('progress', (e) => {
            const li = document.createElement('li');
            li.innerText = e.data;
            logList.appendChild(li);
            logList.scrollTop = logList.scrollHeight; // Auto-scroll
            
            progressStatus.innerText = e.data.substring(2, 20) + '...';
            
            progressStep += 10;
            if (progressStep > 90) progressStep = 90;
            progressBar.style.width = `${progressStep}%`;
        });
        
        eventSource.addEventListener('done', (e) => {
            eventSource.close();
            
            progressBar.style.width = '100%';
            progressStatus.innerText = 'Complete!';
            
            setTimeout(() => {
                progressContainer.classList.add('hidden');
                resultContainer.classList.remove('hidden');
                
                // Set video source
                resultVideo.src = e.data;
                resultVideo.load();
                downloadBtn.href = e.data;
                
                // Reset button
                generateBtn.disabled = false;
                generateBtn.querySelector('span').innerText = 'Generate Another';
                btnLoader.style.display = 'none';
            }, 1000);
        });
        
        eventSource.addEventListener('error', (e) => {
            eventSource.close();
            
            const li = document.createElement('li');
            li.innerText = '❌ Error: ' + e.data;
            li.style.color = '#ef4444';
            logList.appendChild(li);
            
            progressStatus.innerText = 'Failed';
            progressBar.style.background = '#ef4444';
            
            generateBtn.disabled = false;
            generateBtn.querySelector('span').innerText = 'Try Again';
            btnLoader.style.display = 'none';
        });
        
    } catch (err) {
        alert("Error starting generation: " + err.message);
        generateBtn.disabled = false;
        generateBtn.querySelector('span').innerText = 'Generate Video';
        btnLoader.style.display = 'none';
    }
});

// Fullscreen video player support
document.getElementById('fullscreen-btn').addEventListener('click', () => {
    const video = document.getElementById('result-video');
    if (video.requestFullscreen) {
        video.requestFullscreen();
    } else if (video.webkitRequestFullscreen) {
        video.webkitRequestFullscreen(); // Safari support
    } else if (video.msRequestFullscreen) {
        video.msRequestFullscreen(); // IE/Edge support
    }
});
