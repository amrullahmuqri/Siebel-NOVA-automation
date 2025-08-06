import pyautogui as gui
import time
import keyboard
import sys
from a_function import qinterrupt, checkNew, assignTT, importantMSG 

try:
    import msvcrt
    lock_file = open("script3.lock", "w")
    msvcrt.locking(lock_file.fileno(), msvcrt.LK_NBLCK, 1)
except (OSError, IOError):
    print("Script is already running. Exiting.")
    sys.exit()

buttondropdown = r"C:\Users\XL223356\Documents\pyScript\ss\nova\dropdown.png"

def notetype(para1):
    time.sleep(0.2); gui.write(para1); gui.press("Enter"); gui.press("Tab"); time.sleep(0.7)
    if x == "Fault Desc":
        gui.write("yes")
    elif x == "Confirm customer":
        gui.hotkey("ctrl", "v"); gui.write("...")
        assignTT("Pending VASP")
    elif x == "Conclusion":
        gui.hotkey("ctrl", "v"); gui.write("...")
        importantMSG("Closed")
    elif x != "Handover":
        gui.hotkey("ctrl", "v"); gui.write("...")

def RFO(para1,para2,para3,para4):
    while True:
        print("RFO type: ", x)
        RFOpos = gui.locateCenterOnScreen(r"C:\Users\XL223356\Documents\pyScript\ss\nova\RFO.png", region=(193, 215, 250, 515), grayscale=True, confidence=0.8)
        if RFOpos != None:
            gui.click(RFOpos.x + 108, RFOpos.y); gui.write(para1)
            if para4 == "DGA" or para4 == "Port CE" or para4 == "DC":
                for z in range(6):
                    gui.press("Down")
                    time.sleep(0.05)
            gui.press("Enter"); time.sleep(0.2); 
            if para4 == "DGA" or para4 == "DC":
                gui.click(RFOpos.x - 78, RFOpos.y - 120); gui.write("Total Outage")
                gui.press("Enter")
            elif para4 == "Port CE" or para4 == "No fault":
                gui.click(RFOpos.x - 78, RFOpos.y - 120); gui.write("No Impact")
                gui.press("Enter")
            gui.click(RFOpos.x + 108, RFOpos.y + 15); gui.write(para2)
            gui.press("Enter"); time.sleep(0.2)
            gui.click(RFOpos.x + 108, RFOpos.y + 35); gui.write(para3)
            gui.press("Enter"); time.sleep(0.2)
            gui.click(RFOpos.x - 78, RFOpos.y - 25); gui.write("Complete")
            gui.press("Enter")
            gui.click(RFOpos.x - 78, RFOpos.y - 9); gui.write("Resolved")
            gui.press("Enter")
            
            importantMSG("Common Known Cause")
            while True:
                kciPos = gui.locateCenterOnScreen(r"C:\Users\XL223356\Documents\pyScript\ss\nova\KCI.png", region=(602, 177, 193, 584), confidence=0.8)
                if kciPos != None:
                    gui.click(kciPos.x + 90, kciPos.y); gui.write("First level resolution"); gui.press("Enter")
                    break
                else:
                    gui.scroll(100); time.sleep(0.8)
            assignTT("Pending Vasp")
            quit()
        time.sleep(1)
        
x = sys.argv[1]
if x == "DGA":
    RFO("Customer", "Premise Power Issue", "Advise customer", x)
elif x == "DC":
    RFO("Customer", "Premise Power Issue", "Advise customer", x)
elif x == "Port CE":
    RFO("Customer", "Customer Equipment", "Advise customer", x)
elif x == "No fault":
    RFO("Interworking issue", "No fault found", "Advise customer", x)
elif x == "CWL":
    RFO("Interworking issue", "Clear while localizing", "Advise customer", x)

while True:
    checkNew()

    start_time = time.time()
    while True:
        dropdownPos = gui.locateCenterOnScreen(buttondropdown, region=(421, 374, 409, 394), grayscale=True, confidence=0.8)
        if dropdownPos != None:
            gui.click(dropdownPos)
            notetype(x)
            break
        if time.time() - start_time > 12:
            quit()
            break
        qinterrupt()
    break
       
