def split_scenes(script):
    parts = script.split("Scene ")

    scenes = []

    for part in parts:
        if part.strip() == "":
            continue

        if ":" not in part:
            continue
            
        cleaned = part.split(":", 1)[1].strip()

        lines = cleaned.split("\n")

        if len(lines) < 2:
            continue

        visual = lines[0].strip()
        text = " ".join(lines[1:]).replace('"', '').strip()

        scenes.append({
            "visual": visual,
            "text": text
        })

    return scenes

    