import time
import pyautogui as gui
import keyboard
import pygetwindow as gw
import pyperclip

def copyPTT():
    global PTT
    PTT = None
    windows = gw.getWindowsWithTitle("Notepad")
    
    if windows:
        notepad = windows[0]
        notepad.activate()  # Bring to front
        notepad.restore()
        time.sleep(0.5)     # Wait for focus

        # Select and copy text
        gui.hotkey("ctrl", "a")
        time.sleep(0.2)
        gui.hotkey("ctrl", "c")
        time.sleep(0.2)

        PTT = pyperclip.paste()
        print(f"Parent CTT: {PTT}")
        time.sleep(0.2)
        notepad.minimize()
        return PTT
    else:
        print("❌ Notepad window not found!")
        quit()

def startCTT():
    taskbutton = "../ss/nova/task.png"
    ticketbutton = "../ss/nova/createticket.png"
    while True:
        ticketPos = gui.locateCenterOnScreen(ticketbutton, grayscale=True, region=(0, 109, 308, 214), confidence=0.8)
        if ticketPos != None:
            print("Found ticket position")
            gui.click(ticketPos)
            break  
        taskPos = gui.locateCenterOnScreen(taskbutton, grayscale=True, region=(0, 109, 308, 214), confidence=0.8)
        if taskPos != None:
            gui.click(taskPos)
            while True:
                ticketPos = gui.locateCenterOnScreen(ticketbutton, grayscale=True, region=(0, 109, 308, 214), confidence=0.8)
                if ticketPos != None:
                    print("Found ticket position")
                    gui.click(ticketPos)
                    break 
            break

def qinterrupt():
    if keyboard.is_pressed("q"):
        keyboard.release("q")
        quit()

def checkNew():
    buttonnew = r"C:\Users\XL223356\Documents\pyScript\ss\nova\new.png"
    while True:
        newPos = gui.locateCenterOnScreen(buttonnew, region=(93, 178, 122, 589), grayscale=True, confidence=0.8)
        if newPos != None:
            gui.click(newPos.x + 500, newPos.y);
            for x in range(1):
                time.sleep(0.2)
                newPos = gui.locateCenterOnScreen(buttonnew, region=(93, 178, 122, 589), grayscale=True, confidence=0.7)
            gui.click(newPos)
            break
        qinterrupt()
        
def importantMSG(para1):
    start_time = time.time()
    while True:
        importantmsg = gui.locateCenterOnScreen(r"C:\Users\XL223356\Documents\pyScript\ss\nova\importantmessage.png", region=(0, 176, 229, 570), confidence=0.8)
        if importantmsg != None:
            gui.click(importantmsg.x + 165, importantmsg.y); gui.write(para1); gui.press('Enter')
            break
        if time.time() - start_time > 1:
            break

def openNote():
    start_time = time.time()
    while True:
        noteButton = gui.locateCenterOnScreen(r"C:\Users\XL223356\Documents\pyScript\ss\nova\note.png", grayscale=True, confidence=0.8)
        if noteButton != None:
            gui.click(noteButton)
            break
        if time.time() - start_time > 3:
            quit()
            break
        qinterrupt()

def buttonNext():
    nextbutton = "../ss/nova/next.png"
    while True:
        nextPos = gui.locateCenterOnScreen(nextbutton, grayscale=True, region=(848, 156, 518, 612), confidence=0.7)
        if nextPos != None:
            gui.click(nextPos)
            break
   
def assignTT(para1):
    start_time = time.time()
    while True:
        print("Pending assign to: ", para1)
        ttassignPos = gui.locateCenterOnScreen(r"C:\Users\XL223356\Documents\pyScript\ss\nova\ttassign.png", grayscale=True, region=(601, 225, 294, 488), confidence=0.8)
        if ttassignPos != None:
            alreadyAssigned = gui.locateCenterOnScreen(r"C:\Users\XL223356\Documents\pyScript\ss\nova\ttassignVASP.png", grayscale=True, region=(508, 255, 761, 498), confidence=0.9)
            if alreadyAssigned != None:
                break
            else:
                time.sleep(0.3)
                gui.click(ttassignPos.x + 100, ttassignPos.y); gui.write(para1); gui.press("Enter")
                break
        else:
            gui.scroll(3000); time.sleep(0.7)
            
        if time.time() - start_time > 10:
            print("Waiting assign to long. quit")
            quit()
            break
       
def reactiveNext():
    while True:
        Posnetworkticket = gui.locateCenterOnScreen("../ss/nova/[08] networkticket.png", region=(0, 180, 1366, 126), confidence=0.9) 
        if Posnetworkticket != None:
            time.sleep(0.2)
            buttonNext()
            gui.moveTo(100,100)
            break

    while True:
        Posselectcontact = gui.locateCenterOnScreen("../ss/nova/[10] selectcontact.png", region=(0, 180, 1366, 126), confidence=0.9)
        if Posselectcontact != None:
            time.sleep(0.2)
            buttonNext()
            gui.moveTo(100,100)
            break

    while True:
        Posselectreport = gui.locateCenterOnScreen("../ss/nova/[11] selectreport.png", region=(0, 180, 1366, 126), confidence=0.9) 
        if Posselectreport != None:
            time.sleep(0.2)
            buttonNext()
            gui.moveTo(100,100)
            break

def childCTTdetails():
    while True:
        resolutionBox = gui.locateCenterOnScreen("../ss/nova/resolutionbox.png", region=(54, 159, 426, 417), grayscale=True, confidence=0.8)
        if resolutionBox != None:
            time.sleep(0.5)
            gui.click(resolutionBox)
            gui.write("PTT: "); gui.write(PTT)
            break
        else:
            gui.scroll(-600)
            time.sleep(0.5)
            continue

    while True:
        noteButton = gui.locateCenterOnScreen("../ss/nova/note.png", grayscale=True, confidence=0.7)
        if noteButton != None:
            gui.click(noteButton)
            time.sleep(1)
            break

    while True:
        newPos = gui.locateCenterOnScreen("../ss/nova/new.png", region=(93, 178, 122, 589), grayscale=True, confidence=0.8)
        if newPos != None:
            gui.click(newPos)
            time.sleep(1)
            break
        
    while True:
        dropdownPos = gui.locateCenterOnScreen("../ss/nova/dropdown.png", region=(626, 256, 119, 512), grayscale=True, confidence=0.8)
        if dropdownPos != None:
            gui.click(dropdownPos.x + 100, dropdownPos.y)
            gui.write("PTT: "); gui.write(PTT)
            break

    while True:
        importantmsg = gui.locateCenterOnScreen("../ss/nova/importantmessage.png", region=(0, 176, 229, 570), confidence=0.8)
        if importantmsg != None:
            gui.click(importantmsg.x + 165, importantmsg.y)
            gui.write('Refer new TR')
            gui.press('Enter')
            break
    print("Child CTT - Complete")
    quit()
    
def closeTask():
    while True:
        close = gui.locateCenterOnScreen("../ss/nova/current task.png", grayscale=True, region=(0, 206, 287, 151), confidence=0.8)
        if close != None:
            gui.click(close.x + 225, close.y)
            break       
                                           
def novaLast(x):
    versuccess = "../ss/nova/[12] successfulticket.png"
    endticket = "../ss/nova/[13]end_manual.png"
    
    def newCTT():
        print("Copy CTT number")
        Posend = gui.locateCenterOnScreen(endticket, region=(411, 234, 476, 159), confidence=0.8)
        if Posend != None:
            gui.click(Posend.x + 33, Posend.y)
            gui.dragTo(886, 282, 0.4, button='left')
            gui.hotkey('ctrl', 'c')
            global CttNo
            CttNo = pyperclip.paste()
            closeTask()   
            return newCTT 
                        
    while True:
        Possuccess = gui.locateCenterOnScreen(versuccess, region=(0, 180, 1366, 126), confidence=0.7)
        if Possuccess != None:
            time.sleep(0.5)
            newCTT()
            pyperclip.copy(CttNo)
            if x == 'Child':                  
                print("Child CTT")
                while True:
                    finishedPos = gui.locateCenterOnScreen("../ss/nova/buttonfinish.png", region=(1091, 223, 274, 167), confidence=0.9)
                    if finishedPos != None:
                        time.sleep(0.3); gui.doubleClick(finishedPos)
                        break
                break
            else:
                while True:
                    finishedPos = gui.locateCenterOnScreen("../ss/nova/buttonfinish.png", region=(1091, 223, 274, 167), confidence=0.9)
                    if finishedPos != None:
                        time.sleep(0.3); gui.doubleClick(finishedPos)
                        break
                break
    assignTT("Pending TM")

def copyEmail():
    print("Copying email")
    openOutlook() 
    time.sleep(0.3)
    gui.click(1337, 660); time.sleep(0.3); gui.hotkey("ctrl", "a"); gui.hotkey("ctrl", "c")
        
def openOutlook():
    windows = gw.getWindowsWithTitle("Outlook")
    global outlook
    outlook = windows[0]
    #outlook.restore()  
    outlook.activate()
    #outlook.maximize()
    time.sleep(0.5)  
    
def openNova():
    windows = gw.getWindowsWithTitle("Chrome")
    global nova 
    nova = windows[0]
    #nova.restore()  
    nova.activate()
    #nova.maximize()
    time.sleep(0.5)  
     
def cttOutlook(buttonBox):
    subject = "../ss/workMonitor/subject.png"
    templatebutton = "../ss/workMonitor/templatebutton.png"
    
    print("Looking for Outlook")
    openOutlook()
    gui.hotkey('ctrl', 'shift', 'r')
    time.sleep(0.3)

    while True:
        print("Click on the template buttton")
        Postemplate = gui.locateCenterOnScreen(templatebutton, region=(681, 81, 685, 113), confidence=0.9)
        if Postemplate != None:
            gui.click(Postemplate)
            break

    while True:
        print("Meanwhile, insert the CTT into the email subject")
        time.sleep(0.6)
        Possubject = gui.locateCenterOnScreen(subject, grayscale=True, region=(0, 231, 261, 146), confidence=0.8)
        if Possubject != None:
            gui.moveTo(Possubject)
            gui.click(Possubject.x + 100, Possubject.y)
            gui.press('end')
            gui.write(" || TM ")
            gui.write(CttNo)
            if buttonBox == 'Parent': gui.write("<PARENT>")
            break

    while True:
        print("Back to template box, click a template")
        Posbox = gui.locateCenterOnScreen("../ss/nova/tempBox.png", grayscale=True, region=(1012, 189, 353, 178), confidence=0.8)
        if Posbox != None:
            gui.click(Posbox)
            while True:
                print("Inserting CTT into template ")
                PosboxCTT = gui.locateCenterOnScreen("../ss/nova/tempBoxCTT.png", grayscale=True, region=(18, 354, 347, 280), confidence=0.8)
                if PosboxCTT != None:
                    gui.click(PosboxCTT.x + 100, PosboxCTT.y)
                    gui.write(CttNo)
                    if buttonBox == 'Parent': gui.write("<PARENT>") 
                    break
            break
                     
    start_time = time.time()
    while True:
        print("Sending Email")
        if keyboard.is_pressed('q'):
            print("Q pressed. Breaking early.")
            break
        if time.time() - start_time > 1:
            gui.hotkey('alt', 's')
            print("1 seconds passed. Sent alt+S.")
            time.sleep(1.3)
            gui.hotkey('ctrl', 'F2')
            break
        time.sleep(0.1)
        
def get_ticket_map():
    return {
        'ME Default/Link down': {
            'affected': "Line down",
            'category': "Failure",
            'symptom': "ME_Line Down",
            'severity': "1-Critical"
        },
        'ME Packet loss': {
            'affected': "Packet Drop",
            'category': "Performance",
            'symptom': "ME_Packet Loss",
            'severity': "2-High"
        },
        'ME Intermittent': {
            'affected': "Intermittent/Flapping",
            'category': "Performance",
            'symptom': "ME_Line intermittent",
            'severity': "2-High"
        },
        'Link Down': {
            'affected': "Line down",
            'category': "Failure",
            'symptom': "Link Down",
            'severity': "1-Critical"
        }, 
        'Packet loss': {
            'affected': "Packet Drop",
            'category': "Performance",
            'symptom': "Packet Drop/Loss",
            'severity': "2-High"
        },  
        'Intermittent': {
            'affected': "Intermittent/Flapping",
            'category': "Performance",
            'symptom': "Intermittent",
            'severity': "2-High"
        },
        'Utilization': {
            'affected': "Utilization Report",
            'category': "Enquiry",
            'symptom': "Others",
            'severity': "4-Low"
        },
        'HA': {
            'affected': 'General',
            'category': 'Network Request HA',
            'symptom': 'Historical Alarm',
            'severity': '4-Low'
        }
    }