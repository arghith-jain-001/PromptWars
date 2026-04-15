import urllib.request
import json

data = json.dumps({"transit_alert": "Red Line delayed due to switch failure at Downtown Crossing"}).encode('utf-8')
req = urllib.request.Request("http://localhost:8000/api/decode-alert", data=data, headers={'Content-Type': 'application/json'})

try:
    with urllib.request.urlopen(req) as response:
        result = response.read().decode('utf-8')
        print("Response from API: ", result)
except Exception as e:
    print("Error:", e)
