import pyscreenshot as ImageGrab
import time

def take_screenshot():
    time.sleep(1)  # gives you time to switch screen
    img = ImageGrab.grab()
    img.save("screenshot.png")
    return "screenshot.png"
