# AI Video Studio

AI Video Studio is a modern, internship-worthy web application that automatically generates short-form videos from a simple text prompt.

## Features
- **Modern Web UI**: A beautiful, glassmorphic dark-mode frontend built with HTML/CSS and vanilla JS.
- **Real-Time Generation Tracking**: Uses Server-Sent Events (SSE) to stream generation progress to the UI.
- **Smart Script Generation**: Uses Google's Gemini to write engaging scripts divided into scenes.
- **Intelligent Keyword Extraction**: Gemini analyzes scene context to determine the best visual search keywords.
- **Automated Media Fetching**: Connects to the Pexels API to pull high-quality stock imagery.
- **Professional Voiceover**: Integrates with `edge-tts` for high-quality, realistic AI text-to-speech.
- **Video Assembly with Subtitles**: Uses MoviePy and PIL to automatically stitch images together and burn stylized subtitles directly onto the video.

## Prerequisites
1. Python 3.8+
2. A Gemini API Key
3. A Pexels API Key

## Setup

1. **Clone the repository and enter the directory**:
   ```bash
   cd ai_video_generator
   ```

2. **Set up a virtual environment** (recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables**:
   Ensure you have a `.env` file in the root directory with the following keys:
   ```env
   GEMINI_API_KEY="your_gemini_key_here"
   PEXELS_API_KEY="your_pexels_key_here"
   ```

## Running the Application

Start the Flask server:
```bash
python app.py
```

Open your browser and navigate to:
`http://127.0.0.1:5000`

## Architecture
- **Frontend**: `templates/index.html`, `static/style.css`, `static/main.js`
- **Backend API**: `app.py` (Flask)
- **Utilities Pipeline**: `utils/` containing modular logic for scripting, parsing, image fetching, TTS, and video rendering.
