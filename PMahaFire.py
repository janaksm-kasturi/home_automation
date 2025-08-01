import sseclient 
import json
import os
import requests
import threading



path = '/storage/emulated/0/qpython/proj'       # you can change this to your own path
os.chdir(path)

requests.packages.urllib3.util.ssl_.DEFAULT_CIPHERS = "TLS13-CHACHA20-POLY1305-SHA256:TLS13-AES-128-GCM-SHA256:TLS13-AES-256-GCM-SHA384:ECDHE:!COMPLEMENTOFDEFAULT"

class SSEReceiver():
    def __init__(self,url,callback = None, logger = None):
        """
            Args:
                url [string] the full url like 'http://127.0.0.1:6001/event/stream
                callback: the function to be called on event, it should take one argument (the event
                logger: python logger object
        """
        self.url = url
        self.callback = callback
        self.logger = logger

    def thread_function(self):
        self.msgs = sseclient.SSEClient(self.url)
        while self.running:
            try:
                for nextEvent in self.msgs:
                #nextEvent = next(self.msgs)
                    if not self.running:
                        #the thread was cancelled in the meantime
                        break
                    if self.callback:
                        self.callback(nextEvent)
            except Exception as ex:
                    print(f"except {ex}")
        print("SSE Receiver thread finished")

    def start(self):
        """
            call this to start the receiver thread
        """
        self.running = True
        self.thread = threading.Thread(target = self.thread_function)
        self.thread.start()

    def stop(self):
        """
            call this to stop the receiver, it is unfortunately only stopped AFTER the the next event (which will of 
            course not be executed)
        """
        self.running = False


def process(msg): 
  try:
    data = json.loads(msg.data)
    if data is None:
      return 
    home = data["data"]
    lampip = "http://192.168.1.41"
    if "command" in home and "target" in home:
      if  home["command"] != "0":
          key = home["target"] +"," +home["command"] 
          print(key )
          if key == "6,1":
              response = requests.get(lampip+'/lampon',timeout=2)
          elif key == "6,2":
              response = requests.get(lampip+'/lampoff',timeout=2)  
          elif key == "6,3":
              response = requests.get(lampip+'/lamphigh',timeout=2)  
          elif key == "6,4":
              response = requests.get(lampip+'/lamplow',timeout=2)     
          elif key == "7,5":
              response = requests.get(lampip+'/clockindia',timeout=2) 
          elif len(home["target"] )  == 3 :
              with open("rf.txt") as json_file: 
                action = json.load(json_file)
                json_file.close()
                if key in action:
                  timings = action[key]
                  requests.get('http://192.168.1.40/playrf?val='+timings ,timeout=4)
          else :
              with open(home["target"]+".txt") as json_file: 
                target = json.load(json_file)
                json_file.close()
                if key in target:
                  timings = "timings="+ target[key]
                  headers = {'content-type': 'application/x-www-form-urlencoded; charset=UTF-8'}
                  response = requests.post('http://192.168.1.40/play', data=timings,headers=headers,timeout=2)
  except Exception as ex:
                    print(f"except {ex}")

callback = process
ssereceiver = SSEReceiver('https://mahafire-46439.firebaseio.com/home.json' , callback )
ssereceiver. start()
