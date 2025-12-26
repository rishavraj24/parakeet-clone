import re

def clean_ocr_text(text):
    # Remove non-ASCII junk
    text = re.sub(r'[^\x00-\x7F]+', ' ', text)

    # Remove editor/UI noise
    blacklist = [
        "UTF-8", "CRLF", "Spaces", "Ln", "Col",
        "Python", "Go Live", "venv", "MINGW64"
    ]

    lines = text.splitlines()
    clean_lines = []

    for line in lines:
        line = line.strip()
        if len(line) < 5:
            continue

        if any(word.lower() in line.lower() for word in blacklist):
            continue

        clean_lines.append(line)

    return " ".join(clean_lines)
