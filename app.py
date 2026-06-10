import queue
import threading
import uuid
from flask import Flask, render_template, request, Response, jsonify
from utils.script import generate_script
from utils.scenes import split_scenes
from utils.keywords import extract_keywords
from utils.visuals import fetch_image
from utils.voice import generate_voice
from utils.video import create_video

app = Flask(__name__)

# In-memory queues for SSE
progress_queues = {}

def generate_video_task(task_id, topic):
    q = progress_queues.get(task_id)
    def emit(msg, data=""):
        if q:
            q.put(f"event: {msg}\ndata: {data}\n\n")
    
    try:
        emit("progress", "🧠 Generating script with Gemini...")
        script = generate_script(topic)
        if script == "Error generating script":
            emit("error", "Failed to generate script.")
            return
            
        emit("progress", "🎬 Splitting script into scenes...")
        scenes = split_scenes(script)
        
        scene_data = []
        for i, scene in enumerate(scenes):
            emit("progress", f"🔍 Extracting keywords for scene {i+1}/{len(scenes)}...")
            keyword = extract_keywords(scene["visual"])
            
            emit("progress", f"🖼️ Fetching image for scene {i+1} (Keyword: {keyword})...")
            img_path = fetch_image(keyword, i)
            
            scene_data.append({
                "image": img_path,
                "text": scene["text"]
            })
            
        emit("progress", "🎙️ Generating high-quality voiceover...")
        full_text = " ".join([s["text"] for s in scenes])
        audio_path = generate_voice(full_text)
        
        emit("progress", "🎞️ Assembling video and adding subtitles (This may take a minute)...")
        video_path = create_video(scene_data, audio_path)
        
        if video_path:
            # We want to return the web-accessible path
            # video_path is something like static/videos/output.mp4
            web_path = "/" + video_path
            emit("done", web_path)
        else:
            emit("error", "Video generation failed.")
            
    except Exception as e:
        emit("error", str(e))
    finally:
        emit("close", "")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/start_generation', methods=['POST'])
def start_generation():
    topic = request.json.get("topic")
    if not topic:
        return jsonify({"error": "Topic is required"}), 400
        
    task_id = str(uuid.uuid4())
    progress_queues[task_id] = queue.Queue()
    
    # Start task in background thread
    threading.Thread(target=generate_video_task, args=(task_id, topic)).start()
    
    return jsonify({"task_id": task_id})

@app.route('/stream/<task_id>')
def stream(task_id):
    def event_stream():
        q = progress_queues.get(task_id)
        if not q:
            yield "event: error\ndata: Invalid task ID\n\n"
            return
            
        while True:
            msg = q.get()
            yield msg
            if "event: done" in msg or "event: error" in msg or "event: close" in msg:
                break
                
    return Response(event_stream(), mimetype="text/event-stream")

if __name__ == '__main__':
    app.run(debug=True, port=5000)