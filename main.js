
function readTextFile(file, callback) {
    var rawFile = new XMLHttpRequest();
    rawFile.overrideMimeType("application/json");
    rawFile.open("GET", file, true);
    rawFile.onreadystatechange = function () {
        if (rawFile.readyState === 4 && rawFile.status == "200") {
            callback(rawFile.responseText);
        }
    }
    rawFile.send(null);
}
var data1, data2, data3, data4, data5, data8, datarf,dataauto;
readTextFile("1.txt", function (text) {
    data1 = JSON.parse(text);
    console.log(data1);
});
readTextFile("2.txt", function (text) {
    data2 = JSON.parse(text);
    console.log(data2);
});
readTextFile("3.txt", function (text) {
    data3 = JSON.parse(text);
    console.log(data3);
});
readTextFile("4.txt", function (text) {
    data4 = JSON.parse(text);
    console.log(data4);
});
readTextFile("5.txt", function (text) {
    data5 = JSON.parse(text);
    console.log(data5);
});
readTextFile("rf.txt", function (text) {
    datarf = JSON.parse(text);
    console.log(datarf);
});
readTextFile("8.txt", function (text) {
    data8 = JSON.parse(text);
    console.log(data8);
});

readTextFile("timers.txt", function (text) {
    dataauto = JSON.parse(text);
    console.log(dataauto);
    loadAutomations();
});

function getdata(code) {
    var data;
    if (code.startsWith('1'))
        data = data1;
    if (code.startsWith('2'))
        data = data2;
    if (code.startsWith('3'))
        data = data3;
    if (code.startsWith('4'))
        data = data4;
    if (code.startsWith('5'))
        data = data5;
    if (code.startsWith('8'))
        data = data8;
    return data;
}

defaultcallback = function (ret) {
    alert(ret);
}

function callrf(code) {
    var data = datarf;
    var signal = data[code];
    console.log(signal);
    httpGetAsync('http://192.168.1.40/playrf?val='+ signal, defaultcallback);
}

function callSoundBar(code) {
    httpGetAsync('http://192.168.1.40/playSony?val='+ code, defaultcallback);
}

function callir(code) {
    var data = getdata(code);
    var signal = data[code];
    console.log(signal);
    httpPostAsync('http://192.168.1.40/play', 'timings=' + signal, defaultcallback);
}

function httpPostAsync(theUrl, data, callback) {
    var xmlHttp = new XMLHttpRequest();
    xmlHttp.onreadystatechange = function () {
        if (xmlHttp.readyState == 4 && xmlHttp.status == 200)
            callback(xmlHttp.responseText);
    }
    xmlHttp.open("POST", theUrl, true); // true for asynchronous 
    xmlHttp.setRequestHeader("Content-Type", "application/x-www-form-urlencoded; charset=UTF-8");
    xmlHttp.send(data);
}

function callbulb() {
    var xmlHttp = new XMLHttpRequest();
    xmlHttp.onreadystatechange = function () {
        if (xmlHttp.readyState == 4 && xmlHttp.status == 200)
            alert("Ok");
    }
    xmlHttp.open("POST", "https://api.lifx.com/v1/lights/all/toggle", true); // true for asynchronous 
    xmlHttp.setRequestHeader("Authorization", "Bearer ce19fabe90f7006e41ff957bddd6a99f5d8e540b95e02389efe1591c99bbd1de");
    xmlHttp.send(null);
}


////////////////////////// Lamp/Clock/Reminders

defaultcallback = function (ret) {
    //alert(ret);
    console.log(ret);
}
var clockurl = 'http://192.168.1.41/';
var lighturl = 'http://192.168.1.42/';
function callget(call) {
    httpGetAsync(clockurl + call, defaultcallback);
}
function callgetonlight(call,l) {
    if(l==1)
    httpGetAsync(lighturl + call, defaultcallback);
    else
    callget(call);

}
function httpGetAsync(theUrl, callback) {
    var xmlHttp = new XMLHttpRequest();
    xmlHttp.onreadystatechange = function () {
        if (xmlHttp.readyState == 4 && xmlHttp.status == 200)
            callback(xmlHttp.responseText);
    }
    xmlHttp.open("GET", theUrl, true); // true for asynchronous 
    xmlHttp.send(null);
}
window.onload = function () {
    var elems = document.querySelectorAll("input[type=range]");
    M.Range.init(elems);
};


var reminderTimeMin = 0;
var reminderTimeHrs = 0;
function showVal(v, ismin) {
    if (ismin)
        reminderTimeMin = parseInt(v);
    else
        reminderTimeHrs = parseInt(v);
}

function setReminder() {
    var totalTime = 0;
    if (reminderTimeMin != 0)
        totalTime = totalTime + reminderTimeMin;
    if (reminderTimeHrs != 0)
        totalTime = totalTime + (reminderTimeHrs * 60);
    if (totalTime != 0) {
        callget('clocktimer?d=' + totalTime);
    }
}

//////////////////////////////////////// Light
var lightBrightNess = 255;
var lightR,lightG,lightB = 255;
function showLightBrightness(v,l) {
    lightBrightNess = parseInt(v);
    callgetonlight('lampbrightness?val=' + lightBrightNess,l);
}

function setLight(ison,l) {
    if(ison)
        callgetonlight('lampon',l);
    else
        callgetonlight('lampoff',l);
}

function showLightColor(color,l) {
    lightR = parseInt(color.substr(1, 2), 16);
    lightG = parseInt(color.substr(3, 2), 16);
    lightB = parseInt(color.substr(5, 2), 16);
    callgetonlight('lampcolor?r='+ lightR + '&g='+ lightG + '&b='+lightB,l);
}

//////////////////////



document.addEventListener('DOMContentLoaded', function() {
    var elems = document.querySelectorAll('.fixed-action-btn');
    var instances = M.FloatingActionButton.init(elems, {
      direction: 'left'
    });

    var elemsm = document.querySelectorAll('.modal');
    var instancesm = M.Modal.init(elemsm, {
        dismissible: true
      });
  });
        
  function loadAutomations(){

    var completelist= document.getElementById("automations");

    for(var k of dataauto["timers"]){
        var ks = k["action"].split(",");
        var action = ks[1] == '1'?'ON':ks[1] == '2'?'OFF':'NA';
        var template= `<tr><td>${ks[0]}</td>
        <td>${action}</td>
        <td>${k["time"]}</td>
        <td>${k["repeat"]}</td>
        <td>${k["enabled"]}</td>
        </tr>`
        completelist.innerHTML += template;
    }  

     
  }