from gtts import gTTS
import os

def generate_voice(text, filename="output.mp3"):
    tts = gTTS(text=text, lang='en')

    file_path = f"static/audio/{filename}"
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    
    tts.save(file_path)

    return file_path