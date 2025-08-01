import json
import requests

class CommandProcessor():
    def __init__(self):
        print ("Command Processor instance created")

    def process(self, msg): 
        data = json.loads(msg.data)
        if data is None:
            return 
        home = data["data"]
        lampip = "http://192.168.1.41"
        if "command" in home and "target" in home:
            self.processKeys( home["command"],  home["target"])

    def processKeys(self, command, target): 
        try:
            lampip = "http://192.168.1.41"
            if  command != "0":
                key = target +"," +command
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
                elif key == "4,1" or key == "4,2":
                    response = requests.get('http://192.168.1.40/playSony?val=0x540C',timeout=2) 
                elif key == "4,3" or key == "4,4":
                    response = requests.get('http://192.168.1.40/playSony?val=0x4B0D',timeout=2)         
                elif len(target)  == 3 :
                    with open("rf.txt") as json_file: 
                        action = json.load(json_file)
                        json_file.close()
                        if key in action:
                            timings = action[key]
                            requests.get('http://192.168.1.40/playrf?val='+timings ,timeout=4)
                else :
                    with open(target+".txt") as json_file: 
                        target = json.load(json_file)
                        json_file.close()
                        if key in target:
                            timings = "timings="+ target[key]
                            headers = {'content-type': 'application/x-www-form-urlencoded; charset=UTF-8'}
                            response = requests.post('http://192.168.1.40/play', data=timings,headers=headers,timeout=2)
        except Exception as ex:
                            print(f"except {ex}")                             

processor = CommandProcessor()