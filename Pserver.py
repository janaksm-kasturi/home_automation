import http.server
import socketserver
import os
from datetime import datetime

from androidhelper import Android

 
path = '/storage/emulated/0/qpython/proj'       # you can change this to your own path
os.chdir(path)

PORT = 8000

class HTTPWebSocketsHandler(http.server.SimpleHTTPRequestHandler):

  
  def do_GET(self):
        if self.path.endswith("alarm"):
           print("Alarm Triggered")
           self.playAlarm()
           print("Alarm Triggered")
           http.server.SimpleHTTPRequestHandler.do_GET(self)
        if self.path.endswith("time"):
           now = datetime.now()
           print(now)
           self.send_response(200)
           self.send_header("Content-type", "text/json")
           self.end_headers()
           self.wfile.write((str(now.hour)+':'+str(now.minute)).encode())
        else:
           http.server.SimpleHTTPRequestHandler.do_GET(self)

  def playAlarm(self):
        droid = Android()
        print("Alarm Triggered 3")
        intent2start = droid.makeIntent("android.intent.action.VIEW", "https://www.youtube.com/watch?v=cxLG2wtE7TM", None, None, None, None, None, None)
        droid.mediaPlay("/storage/emulated/0/qpython/proj/Song.mp3")
        droid.eventWait(30000)
        droid.mediaPlayClose()
        droid.startActivityIntent(intent2start.result, False)
        print("Alarm Triggered 4")
        



with socketserver.TCPServer(("", PORT), HTTPWebSocketsHandler) as httpd:
    print("serving at port", PORT)
    httpd.serve_forever()
    