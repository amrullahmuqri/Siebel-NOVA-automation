import pyautogui as gui
import keyboard
import time
import sys
from a_function import buttonNext, childCTTdetails, copyEmail, novaLast, cttOutlook, reactiveNext, startCTT, get_ticket_map, openOutlook, openNova, copyPTT
import pyperclip
import pygetwindow as gw

try:
    import msvcrt
    lock_file = open("script1.lock", "w")
    msvcrt.locking(lock_file.fileno(), msvcrt.LK_NBLCK, 1)
except (OSError, IOError):
    print("Script is already running. Exiting.")
    sys.exit()

buttondropdown = "../ss/nova/dropdown.png"
searchbutton = "../ss/nova/search.png"

firstcheck = "../ss/nova/[00] existingcustomer.png"
secondcheck = "../ss/nova/[00] searchbanner.png"
activecustomer = "../ss/nova/[00] searchcustomer.png"
verifycustinfo = "../ss/nova/[01] verifycustomerinfo.png"
verifyselecttype = "../ss/nova/[02] selecttype.png"
verticketdetails = "../ss/nova/[06] ticketdetails.png"


def cttType():      
    while True:
        global ticketsubtype
        ticketsubtype = gui.locateCenterOnScreen("../ss/nova/manual/ttsubtype.png", region=(606, 204, 454, 473), confidence=0.9)
        if ticketsubtype != None:
            gui.click(ticketsubtype.x + 215, ticketsubtype.y)
            if cttTypeBox == 'Reactive':
                gui.write("Reactive"); gui.press("Down")
            else:
                gui.write("Proactive"); gui.press("Down")
            gui.press("Enter")
            break
        
    gui.click(ticketsubtype.x + 215, ticketsubtype.y + 72)
    
    ticket_map = get_ticket_map()

    def fill_details(data):
        gui.write(data['affected']); gui.press("enter")
        gui.click(ticketsubtype.x + 215, ticketsubtype.y + 92)
        gui.write(data['category']); gui.press("enter")
        gui.click(ticketsubtype.x + 215, ticketsubtype.y + 128)
        gui.write(data['symptom']); gui.press("enter")
        gui.click(ticketsubtype.x + 215, ticketsubtype.y + 148); gui.write("email"); gui.press("enter")
        gui.click(ticketsubtype.x + 215, ticketsubtype.y + 165); gui.write("email"); gui.press("enter")
        gui.click(ticketsubtype.x + 215, ticketsubtype.y + 185)
        gui.write(data['severity']); gui.press("enter")

    if typeBox in ticket_map:
        fill_details(ticket_map[typeBox])
    else:
        print(f"Unhandled typeBox: {typeBox}")
        
LD_clipboard = pyperclip.paste()
cttTypeBox = gui.confirm(text='Choose CTT type', title='CTT Automation', buttons=['Reactive', 'Proactive'])
match cttTypeBox:
    case 'Reactive':
        typeBox = gui.confirm(text='Choose CTT type', title='CTT Automation - Reactive', buttons=['ME Default/Link down', 'ME Packet loss', 'ME Intermittent' ,'Utilization', 'HA', 'Link Down', 'Packet loss', 'Intermittent'])
    case 'Proactive':
        typeBox = gui.confirm(text='Choose CTT type', title='CTT Automation - Proactive', buttons=['WIP'])
            
buttonBox = gui.confirm(text='Choose Single or Child TT', title='CTT Automation', buttons=['Single', 'Parent', 'Child'])   
if buttonBox == 'Child':   
    PTT = copyPTT()
    
startCTT()
while True: # Search customer
    while True:
        Posexistingcustomer = gui.locateCenterOnScreen(firstcheck, grayscale=True, region=(0, 189, 1366, 172), confidence=0.75)
        if Posexistingcustomer != None:
            print("Checks 1")
            buttonNext()
            while True:
                possearchbanner = gui.locateCenterOnScreen(secondcheck, grayscale=True, region=(0, 189, 1366, 172), confidence=0.75)
                if possearchbanner != None:
                    break
            break
    while True:
        typePos = gui.locateCenterOnScreen("../ss/nova/type.png", grayscale=True, confidence=0.8)
        if typePos != None:
            time.sleep(0.3)
            gui.click(typePos.x + 98, typePos.y)
            time.sleep(0.3)
            gui.write("serv"); gui.press("enter")
            time.sleep(0.3)
            while True:
                confirm = gui.locateCenterOnScreen("../ss/nova/confirm0.png", region=(271, 255, 664, 462), confidence=0.9)
                if confirm != None:
                    print("Service /")
                    time.sleep(0.1)
                    break
            break
    gui.click(typePos.x + 98, typePos.y + 20)
    gui.write("hsbb"); gui.press("enter")
    time.sleep(1.3)
    while True:
        confirm = gui.locateCenterOnScreen("../ss/nova/confirm1.png", region=(271, 255, 664, 462), confidence=0.9)
        if confirm != None:
            print("HSBB /")
            time.sleep(0.1)
            break
    gui.click(typePos.x + 98, typePos.y + 36)
    gui.write(LD_clipboard, interval=0)
    while True:
        searchPos = gui.locateCenterOnScreen(searchbutton, grayscale=True, region=(370, 415, 526, 217), confidence=0.8)
        if searchPos != None:
            gui.click(searchPos)
            break
    while True:
        versearchcust = gui.locateCenterOnScreen(activecustomer, region=(658, 507, 550, 158), confidence=0.9)
        if versearchcust != None:
            gui.click(versearchcust)
            buttonNext()
            break
    break

while True: # Verify customer info
    Posverifyinfo = gui.locateCenterOnScreen(verifycustinfo, region=(0, 180, 1366, 126), confidence=0.9)
    if Posverifyinfo != None:
        print("Checks 2")
        while True:
            nextPos = gui.locateCenterOnScreen("../ss/nova/next.png", grayscale=True, confidence=0.8)
            if nextPos == None:
                gui.moveTo(1312, 537)
                gui.scroll(-900)
                gui.click(1356, 728)
            else: 
                gui.click(nextPos)
                break
        break

while True: # Select type
    Posselecttype = gui.locateCenterOnScreen(verifyselecttype, region=(0, 180, 1366, 126), confidence=0.9)
    if Posselecttype != None:
        print("Checks 3")
        time.sleep(0.5)
        gui.click(336, 348)
        buttonNext()
        break

while True: # Trouble ticket details
    Posticketdetails = gui.locateCenterOnScreen(verticketdetails, region=(0, 180, 1366, 126), confidence=0.9)
    if Posticketdetails != None:
        print("Checks 4")
        cttType()
        if buttonBox == 'Child':
            print('Child button pressed')
            gui.click(ticketsubtype.x - 200, ticketsubtype.y); gui.write("PTT: "+ PTT)
            buttonNext()
            reactiveNext()
            novaLast('Child')
            childCTTdetails()
        else:
            copyEmail()
            openNova(); gui.click(ticketsubtype.x - 200, ticketsubtype.y); gui.hotkey("ctrl", "v")
            buttonNext()
            reactiveNext()
            novaLast(None)
        cttOutlook(buttonBox)
        break
    




        




