import os
import textwrap
from moviepy import ImageClip, AudioFileClip, concatenate_videoclips
from moviepy.video.fx import Crop
from PIL import Image, ImageDraw, ImageFont

def add_text_to_image(image_path, text, index):
    img = Image.open(image_path)
    # Resize image to a standard 1080x1920 (TikTok/Reel style) or 1920x1080
    # Let's target 1920x1080 for standard YouTube HD
    img = img.resize((1920, 1080), Image.Resampling.LANCZOS)
    draw = ImageDraw.Draw(img)
    width, height = img.size
    
    try:
        # Better fallback font for Linux
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 60)
    except:
        font = ImageFont.load_default()

    # Wrap text
    lines = textwrap.wrap(text, width=45)
    
    # Calculate total text height
    total_text_height = 0
    line_heights = []
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        h = bbox[3] - bbox[1]
        line_heights.append(h)
        total_text_height += h + 15
        
    y = height - total_text_height - 100 # Margin from bottom
    
    for i, line in enumerate(lines):
        bbox = draw.textbbox((0, 0), line, font=font)
        w = bbox[2] - bbox[0]
        x = (width - w) / 2
        
        # Shadow / Stroke
        shadow_color = "black"
        stroke_width = 3
        for dx in range(-stroke_width, stroke_width+1):
            for dy in range(-stroke_width, stroke_width+1):
                draw.text((x+dx, y+dy), line, font=font, fill=shadow_color)
                
        # Main Text
        draw.text((x, y), line, font=font, fill="yellow")
        y += line_heights[i] + 15
        
    out_path = image_path.replace(".jpg", f"_text_{index}.jpg")
    img.save(out_path)
    return out_path

def create_video(scene_data, audio_path):
    clips = []
    audio = AudioFileClip(audio_path)
    
    valid_scenes = [s for s in scene_data if s["image"]]
    duration_per_image = audio.duration / max(1, len(valid_scenes))

    for i, scene in enumerate(valid_scenes):
        img_path = scene["image"]
        text = scene["text"]
        
        # Add subtitles via PIL
        subtitled_img_path = add_text_to_image(img_path, text, i)
        
        clip = ImageClip(subtitled_img_path).with_duration(duration_per_image)
        clips.append(clip)

    if not clips:
        return None

    video = concatenate_videoclips(clips, method="compose")
    
    # Ensure dimensions are even numbers for yuv420p compatibility
    w, h = video.size
    video = video.with_effects([Crop(x1=0, y1=0, x2=w - w % 2, y2=h - h % 2)])

    video = video.with_audio(audio)

    import uuid
    output_filename = f"output_{uuid.uuid4().hex}.mp4"
    output_path = f"static/videos/{output_filename}"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    video.write_videofile(output_path, fps=24, audio_codec="aac", ffmpeg_params=["-pix_fmt", "yuv420p", "-movflags", "+faststart"])
    
    video.close()
    audio.close()
    for clip in clips:
        clip.close()

    return output_path

