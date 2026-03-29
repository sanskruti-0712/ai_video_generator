from utils.script import generate_script
from utils.scenes import split_scenes
from utils.keywords import extract_keywords

topic = "Why discipline beats motivation"

script = generate_script(topic)
print("RAW SCRIPT:\n", script)

if script == "Error generating script":
    print("Failed to generate script due to API error. Exiting.")
    exit(1)

scenes = split_scenes(script)

# print("\nSCENES LIST:")
# for i, scene in enumerate(scenes):
#     print(f"\nScene {i+1}")
#     print(scene["visual"])
#     print(scene["text"])


for scene in scenes:
    keyword = extract_keywords(scene["visual"])
    print("KEYWORD:", keyword)

from utils.visuals import fetch_image

for i, scene in enumerate(scenes):
    keyword = extract_keywords(scene["visual"])
    
    image_path = fetch_image(keyword, i)
    
    print(f"Scene {i+1} Image:", image_path)

from utils.voice import generate_voice

# Combine all text
full_text = " ".join([scene["text"] for scene in scenes])

audio_path = generate_voice(full_text)

print("Audio saved at:", audio_path)

from utils.video import create_video

image_paths = []

for i, scene in enumerate(scenes):
    keyword = extract_keywords(scene["visual"])
    img_path = fetch_image(keyword, i)
    
    if img_path:
        image_paths.append(img_path)

video_path = create_video(image_paths, audio_path)

print("VIDEO CREATED AT:", video_path)