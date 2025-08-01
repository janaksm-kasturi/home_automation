
import json
import os
import requests
from threading import Thread
import threading
from datetime import datetime


path = '/storage/emulated/0/qpython/proj'       # you can change this to your own path
os.chdir(path)
event = threading.Event()
# timers

class Timers():
    def __init__(self,callback ):
        self.callback = callback

    def thread_function(self):
        while self.running:
            try:
                with open("timers.txt") as json_file: 
                  timers = json.load(json_file)
                  json_file.close()
                  now = datetime.now()
                  hit = False
                  dt_string = now.strftime("%H:%M")
                  for v in timers["timers"]:
                    if v["time"] == dt_string and str(now.weekday()) in v["repeat"] and v["enabled"]:
                      print("calling *** =", v["action"])
                      ct=v["action"].split(",")
                      hit = True
                      self.callback(ct[1],ct[0])
                      event.wait(2)
                  if hit:
                    hit = False
                    event.wait(60)
            except Exception as ex:
                 print(f"except {ex}")
            #print("Timer thread finished")
            

    def start(self):
        self.running = True
        self.thread = threading.Thread(target = self.thread_function)
        self.thread.start()

    def stop(self):
        self.running = False



def processKey(command, target): 
  try:
    lampip = "http://192.168.1.41"
    key = key = target +","+ command 
    print("doing:",key )
    if key == "6,1":
        requests.get(lampip+'/lampon',timeout=2)
    elif key == "6,2":
        requests.get(lampip+'/lampoff',timeout=2)  
    elif key == "6,3":
        requests.get(lampip+'/lamphigh',timeout=2)  
    elif key == "6,4":
        requests.get(lampip+'/lamplow',timeout=2)     
    elif key == "7,5" :
        requests.get(lampip+'/clockindia',timeout=2) 
    elif len(target)  == 3 :
        with open("rf.txt") as json_file: 
            action = json.load(json_file)
            json_file.close()
            if key in action:
                timings = action[key]
                requests.get('http://192.168.1.40/playrf?val='+timings ,timeout=4)
    else :
        with open(target+".txt") as json_file: 
            action = json.load(json_file)
            json_file.close()
            if key in action:
                timings = "timings="+ action[key]
                headers = {'content-type': 'application/x-www-form-urlencoded; charset=UTF-8'}
                requests.post('http://192.168.1.40/play', data=timings,headers=headers,timeout=2)
  except Exception as ex:
      print(f"except {ex}")
      print("Oops! ")

 

callback1 = processKey
timers = Timers(callback1)
timers.start()
