import requests
import psutil
import os
import time
from dotenv import load_dotenv

load_dotenv()
client_name = os.getenv("CLIENT_NAME")
server_access_token = os.getenv("SERVER_ACCESS_TOKEN")

def get_initial_details():
    # CPU
    physical_cpu_count = str(psutil.cpu_count(logical=False))
    cpu_count = str(psutil.cpu_count(logical=True))

    detail_json = {
        "client_name": client_name,
        "server_access_token": server_access_token,
        "physical_cpu_count": physical_cpu_count,
        "cpu_count": cpu_count
    }
    requests.post(f"{os.getenv("SERVER_ACCESS_URL")}/status?status_type=1", json=detail_json)

def get_system_resources():
    print("hi")

def run():
    while True:
        get_system_resources()
        time.sleep(1)

if __name__ == "__main__":
    get_initial_details()
    run()