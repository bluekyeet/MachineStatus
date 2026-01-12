import requests
import psutil
res = requests.post('http://localhost:5000/status', json={"mytext":"lalala"})
if res.ok:
    print(res.json())