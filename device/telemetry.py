import requests

BASE_URL = "http://localhost:3000"


def send(data):
    try:
        requests.post(f"{BASE_URL}/telemetry", json=data)
    except Exception as e:
        print("Telemetry Error:", e)


def get_command():
    try:
        response = requests.get(f"{BASE_URL}/command")
        return response.json().get("command")
    except Exception as e:
        print("Command Error:", e)
        return None


def acknowledge_command():
    try:
        requests.post(f"{BASE_URL}/command/ack")
    except Exception as e:
        print("Ack Error:", e)