import asyncio
import edge_tts
import os
import uuid

async def _generate(text, file_path):
    communicate = edge_tts.Communicate(text, "en-US-ChristopherNeural")
    await communicate.save(file_path)

def generate_voice(text, filename=None):
    if filename is None:
        filename = f"output_{uuid.uuid4().hex}.mp3"
    file_path = f"static/audio/{filename}"
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    
    asyncio.run(_generate(text, file_path))

    return file_path