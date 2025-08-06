import pyautogui as gui
import time
import keyboard
import sys
from a_function import openNote, qinterrupt

try:
    import msvcrt
    lock_file = open("script.lock", "w")
    msvcrt.locking(lock_file.fileno(), msvcrt.LK_NBLCK, 1)
except (OSError, IOError):
    print("Script is already running. Exiting.")
    sys.exit()

query = r"C:\Users\XL223356\Documents\pyScript\ss\nova\query.png"

x = sys.argv[1]
while True:
    queryPos = gui.locateCenterOnScreen(query, region=(81, 186, 440, 180), grayscale=True, confidence=0.8)
    if queryPos != None:
        gui.click(queryPos); time.sleep(0.35)
        gui.click(queryPos.x - 100, queryPos.y + 40)
        #gui.write("1-"); 
        gui.hotkey('ctrl', 'v'); time.sleep(0.3); gui.press('Enter'); time.sleep(0.5)
        if x == 'all':
            gui.click(queryPos.x- 170, queryPos.y); gui.typewrite(['Down', 'Enter']); time.sleep(1); gui.click(queryPos.x - 100, queryPos.y + 40)
        else:
            gui.click(queryPos.x - 100, queryPos.y + 40)
        break
    
openNote()    
