from moviepy import ImageClip, AudioFileClip, concatenate_videoclips

from moviepy.video.fx import Crop

def create_video(image_paths, audio_path):
    clips = []

    audio = AudioFileClip(audio_path)
    duration_per_image = audio.duration / len(image_paths)

    for img in image_paths:
        clip = ImageClip(img).with_duration(duration_per_image)
        clips.append(clip)

    video = concatenate_videoclips(clips, method="compose")
    
    # Ensure dimensions are even numbers for yuv420p compatibility
    w, h = video.size
    video = video.with_effects([Crop(x1=0, y1=0, x2=w - w % 2, y2=h - h % 2)])

    video = video.with_audio(audio)

    output_path = "static/videos/output.mp4"
    import os
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    video.write_videofile(output_path, fps=24, audio_codec="aac", ffmpeg_params=["-pix_fmt", "yuv420p"])
    video.close()
    audio.close()
    for clip in clips:
        clip.close()

    return output_path

