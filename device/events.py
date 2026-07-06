from datetime import datetime
import requests

BACKEND_URL = "http://localhost:3000/event"


class EventLogger:

    def __init__(self):
        self.logs = []

    def log(self, event):

        timestamp = datetime.now().strftime("%H:%M:%S")

        message = f"[{timestamp}] {event}"

        self.logs.append(message)

        print(message)

        try:
            requests.post(
                BACKEND_URL,
                json={
                    "event": event
                },
                timeout=2
            )
        except:
            pass