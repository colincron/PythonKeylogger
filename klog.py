from pynput import keyboard
from loguru import logger

logger.add("keyboard_output.log")

def on_press(key):
    logger.info(key)

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
