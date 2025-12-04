#!/usr/bin/python
from sense_hat import SenseHat
import sys

sense = SenseHat()

HTML_START = """
<html>
<head>
	<meta http-equiv="refresh" content="5">
	<title>Current Temperature</title>
    
    <style>
    :root {
    --hotter: #EDAFB8;
    --colder: #95B8D1; 
    --noChange: #F7E7A9; 
    --bg: var(--colder);
    }
    
    body {
    display: flex; 
    flex-direction: column; 
    align-items: center;
    }
    
    #current, #old{ 
    margin: 20px; 
    padding: 10px; 
    font-size: 3rem; 
    background-color: var(--bg); 
    border-radius: 20%; 
    text-align: center; 
    width: 50%;
    }
    </style>
</head>
<body>
"""

HTML_END = """
</body>
</html>
"""

GREEN = [0, 255, 0]
RED = [255, 0, 0]
YELLOW = [255, 255, 0]

def application(env, start_response):
    status = "200 OK"
    
    headers = [("Content-type", "text/html")]
    start_response(status, headers)
    
    body = HTML_START #no square brackets
    
    try:
        temp = sense.get_temperature()
        body += "<p id='current'> The pi is currently: " + str(round(temp, 2)) + "&degC\n </p>"
        
        oldTemp = readTemp("tempData.txt")
        
        body += "<br> <p id='old'> The last recorded temperature was: " + str(round(oldTemp, 2)) + "&degC\n </p>"
        
        if temp > oldTemp:
            sense.set_pixel(0, 0, RED)
            css_override = "<style>:root { --bg: var(--hotter); }</style>"
        elif temp < oldTemp:
            sense.set_pixel(0, 0, GREEN)
            css_override = "<style>:root { --bg: var(--colder); }</style>"
        else:
            sense.set_pixel(0, 0, YELLOW)
            css_override = "<style>:root { --bg: var(--noChange); }</style>"
            
        body += css_override
        
        writeTemp(temp, "tempData.txt")
        
    except Exception as details:
        sys.stdout.write(str(details))
        body += "Error\n" + str(details)
        
    finally:
        body += HTML_END
        
    yield bytes(body, encoding='utf-8')
    
def writeTemp(temp, fileName):
    f = open(fileName, "w")
    f.write(str(temp))
    f.close()
    
def readTemp(fileName):
    f = open(fileName, "r")
    temp = f.read()
    f.close()
    return float(temp)
