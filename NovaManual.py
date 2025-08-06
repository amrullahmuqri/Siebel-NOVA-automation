import pyautogui as gui
import keyboard
import time
import sys
from a_function import assignTT, buttonNext, childCTTdetails, copyEmail, cttOutlook, get_ticket_map, novaLast, copyPTT, startCTT; cttOutlook; assignTT; copyEmail, get_ticket_map
import pyperclip

try:
    import msvcrt
    lock_file = open("script2.lock", "w")
    msvcrt.locking(lock_file.fileno(), msvcrt.LK_NBLCK, 1)
except (OSError, IOError):
    print("Script is already running. Exiting.")
    sys.exit()

downscroll = "../ss/nova/manual/scrollbuttondown.png"
dnb = "../ss/nova/manual/dnb.png"

firstpage = "../ss/nova/[00] existingcustomer.png"
ticketdetails = "../ss/nova/[06] ticketdetails.png"

def cttType():
    while True:
        global ticketsubtype 
        ticketsubtype = gui.locateCenterOnScreen("../ss/nova/manual/ttsubtype.png", region=(606, 204, 454, 473), confidence=0.9)
        if ticketsubtype != None:
            gui.click(ticketsubtype.x + 215, ticketsubtype.y)
            
            if cttCat == "Proactive":
                gui.write("Manual Trouble ReportProactive")
            else:
                gui.write("Manual Trouble ReportReactive")
            
            gui.press("enter")
            break

    gui.click(ticketsubtype.x + 215, ticketsubtype.y + 109)
    gui.write(LD_clipboard)
    
    ticket_map = get_ticket_map()
    
    def fill_details(data):
        gui.click(ticketsubtype.x + 215, ticketsubtype.y + 126)
        gui.write(data['affected']); gui.press('enter')
        gui.click(ticketsubtype.x + 215, ticketsubtype.y + 146)
        gui.write(data['category']); gui.press('enter')
        gui.click(ticketsubtype.x + 215, ticketsubtype.y + 180)
        gui.write(data['symptom']); gui.press('enter')
        gui.click(ticketsubtype.x + 215, ticketsubtype.y + 200); gui.write("email"); gui.press("enter")
        gui.click(ticketsubtype.x + 215, ticketsubtype.y + 220); gui.write("email"); gui.press("enter")
        gui.click(ticketsubtype.x + 215, ticketsubtype.y + 240)
        gui.write(data['severity']); gui.press('enter')
        
    if typeBox in ticket_map:
        fill_details(ticket_map[typeBox])
    else:
        print(f"Unhandled typeBox: {typeBox}")
        gui.alert('None in ticket_map')
            
LD_clipboard = pyperclip.paste()
cttCat = gui.confirm(text='Choose CTT type', title='CTT Automation', buttons=['Reactive', 'Proactive'])
match cttCat:
    case "Reactive":
        typeBox = gui.confirm(text='Choose CTT type', title='CTT Automation', buttons=['Link Down', 'Packet loss', 'HA'])
        
    case "Proactive":
        typeBox = gui.confirm(text='Choose CTT type', title='CTT Automation', buttons=['Link Down'])
        
buttonBox = gui.confirm(text='Choose Single or Child TT', title='CTT Automation', buttons=['Single', 'Parent', 'Child'])
if buttonBox == "Child":
    PTT = copyPTT()
   
startCTT()

while True:
    Posfirstpage = gui.locateCenterOnScreen(firstpage, region=(0, 180, 1366, 126), confidence=0.9)
    if Posfirstpage != None:
        while True:
            dropdownPos = gui.locateCenterOnScreen("../ss/nova/dropdown.png", region=(274, 280, 523, 406), grayscale=True, confidence=0.8)
            if dropdownPos != None:
                gui.click(dropdownPos)
                break
        gui.write("partner"); gui.press("enter")
        buttonNext()
        break
    
while True:
    queryPos = gui.locateCenterOnScreen("../ss/nova/query.png", confidence=0.7)
    if queryPos != None:
        gui.click(queryPos); time.sleep(0.3); gui.write("DNB"); gui.press("Enter")
        break

while True:
    dnbPos = gui.locateCenterOnScreen(dnb, grayscale=True, confidence=0.7)
    if dnbPos != None:
        gui.click(dnbPos)
        buttonNext()
        break

while True:
    Posticketdetails = gui.locateCenterOnScreen(ticketdetails, region=(0, 180, 1366, 126), confidence=0.9)
    if Posticketdetails != None:
        cttType()
        if buttonBox == 'Child':
            print('Child button pressed')
            while True:
                gui.click(ticketsubtype.x - 200, ticketsubtype.y); gui.write("PTT: "+ PTT)
                buttonNext()
                novaLast('Child')
                childCTTdetails()
        else:
            copyEmail()
            time.sleep(0.5); gui.hotkey("alt", "tab"); time.sleep(0.3); gui.click(ticketsubtype.x - 200, ticketsubtype.y); gui.hotkey("ctrl", "v")
            buttonNext()
            novaLast(None)
            
        if cttCat == 'Reactive':
            cttOutlook(buttonBox)
        
        break
    


