import http.server
import socketserver
import sseclient 
import os
import requests
import threading
from PProcessor import processor
from datetime import datetime
import json
 
 
 
path = '/storage/emulated/0/qpython/proj'       # you can change this to your own path
os.chdir(path)
PORT = 8000

    

requests.packages.urllib3.util.ssl_.DEFAULT_CIPHERS = "TLS13-CHACHA20-POLY1305-SHA256:TLS13-AES-128-GCM-SHA256:TLS13-AES-256-GCM-SHA384:ECDHE:!COMPLEMENTOFDEFAULT"

class SSEReceiver():
    def __init__(self,url,callback = None, logger = None):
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
        self.running = True
        self.thread = threading.Thread(target = self.thread_function)
        self.thread.start()

    def stop(self):
        self.running = False


ssereceiver = SSEReceiver('https://mahafire-46439.firebaseio.com/home.json' , processor.process )
ssereceiver.start()

event = threading.Event()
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

 
callback1 = processor.processKeys
timers = Timers(callback1)
timers.start()



class HTTPWebSocketsHandler(http.server.SimpleHTTPRequestHandler):
  def do_GET(self):
    http.server.SimpleHTTPRequestHandler.do_GET(self)
 
        

with socketserver.TCPServer(("", PORT), HTTPWebSocketsHandler) as httpd:
    print("serving at port", PORT)
    httpd.serve_forever()