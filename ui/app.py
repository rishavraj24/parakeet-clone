from ui.hotkey_listener import start_listener
from ui.overlay import show_overlay
from main import run_pipeline
from ai.ask_ai import ask_ai

def on_hotkey():
    try:
        question = run_pipeline()

        if not question or len(question.strip()) < 5:
            show_overlay("No valid question detected")
            return

        answer = ask_ai(question)   # 🔥 SAME FUNCTION THAT WORKS
        show_overlay(answer)        # 🔥 DIRECT OVERLAY

    except Exception as e:
        show_overlay(f"Error:\n{e}")

print("Assistant running in background...")
start_listener(on_hotkey)
