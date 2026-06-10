import re

def split_scenes(script):
    # Split the script into scenes by looking for "Scene <number>" case-insensitively
    parts = re.split(r'(?i)Scene\s+\d+[:\s]*', script)
    scenes = []

    for part in parts:
        part = part.strip()
        if not part:
            continue
            
        # Split part into lines
        lines = part.split('\n')
        visual_lines = []
        text_lines = []
        is_text = False
        
        for line in lines:
            line_stripped = line.strip()
            if not line_stripped:
                continue
            
            # Check if this line marks the start of the Text section
            if re.match(r'(?i)^\*?\*?\s*Text\s*:', line_stripped):
                is_text = True
            
            if is_text:
                text_lines.append(line_stripped)
            else:
                visual_lines.append(line_stripped)
                
        # Join lines
        visual = "\n".join(visual_lines).strip()
        text = "\n".join(text_lines).strip()
        
        # Clean up prefix labels
        visual = re.sub(r'(?i)^\*?\*?\s*Visual\s*:\s*\*?\*?', '', visual).strip()
        text = re.sub(r'(?i)^\*?\*?\s*Text\s*:\s*\*?\*?', '', text).strip()
        
        # Clean up quotes and trailing asterisks
        visual = visual.strip('*').strip()
        text = text.replace('"', '').replace('“', '').replace('”', '').strip('*').strip()
        
        if visual or text:
            scenes.append({
                "visual": visual,
                "text": text
            })
            
    return scenes

    