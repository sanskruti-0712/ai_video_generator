from utils.gemini import call_gemini

def generate_script(topic):
    prompt = f"""
You are generating structured data for an AI video system.

Topic: "{topic}"

You MUST follow this format EXACTLY.

Scene 1:
Visual: A short description of what should be shown (no emotions, no labels)
Text: The spoken dialogue (1-2 lines)

Scene 2:
Visual: ...
Text: ...

Scene 3:
Visual: ...
Text: ...

Scene 4:
Visual: ...
Text: ...

Scene 5:
Visual: ...
Text: ...

STRICT RULES:
- DO NOT write "Hook", "Problem", etc.
- DO NOT include instructions like (very engaging, emotional)
- DO NOT include "Image:"
- ONLY plain descriptions
- Each Visual must describe a real scene
- Each Text must be clean spoken sentence
- Follow format EXACTLY
"""
    result = call_gemini(prompt)
    if result:
        return result
    else:
        return "Error generating script"
    