import os
from utils.video import create_video

# Create static/videos directory if it doesn't exist
os.makedirs("static/videos", exist_ok=True)

image_paths = [
    "static/images/scene_0.jpg",
    "static/images/scene_1.jpg",
    "static/images/scene_2.jpg",
    "static/images/scene_3.jpg",
    "static/images/scene_4.jpg"
]
audio_path = "static/audio/output.mp3"

create_video(image_paths, audio_path)
