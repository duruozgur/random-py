import time
import random

rooms = {
    "main" : ["mcorr1","mcorr2","hall"],
    "mcorr1" : ["1"],
    "mcorr2" : ["2"],
    "1" : ["1vent"],
    "2" : ["2vent"],
    "2vent" : ["y"],
    "1vent" : ["y"],
    "hall" : ["y"]
}

room = "main"

while True:
    time.sleep(2.5)
    lvl = random.randint(1,20)
    passing = random.randint(1,23)
    if lvl > passing:
        new=random.choice(rooms[room])
        room = new
        time.sleep(0.6)
    else:
        time.sleep(3.4)
        
    if room == "hall":
        time.sleep(2.9)
        print("there is something approaching...(hall)")
        time.sleep(5)
        
    if room == "1vent" or "2vent":
        time.sleep(0.7)
        print("something is inside the vents... hide?")
        time.sleep(5)
        
    if room == "y":
        break
    
    print(room)
        
if room == "y":
    print("exited")