from screenshot.capture import take_screenshot
from ocr.extract_text import extract_text
from ai.clean_text import clean_ocr_text
from ai.detect_question import detect_question

def run_pipeline():
    img_path = take_screenshot()
    raw_text = extract_text(img_path)
    clean_text = clean_ocr_text(raw_text)
    question = detect_question(clean_text)
    return question
