import keyboard

def start_listener(callback):
    keyboard.add_hotkey("alt+q", callback)
    keyboard.wait()
