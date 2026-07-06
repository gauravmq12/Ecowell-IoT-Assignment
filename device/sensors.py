import random
from config import *


class Sensors:
    def __init__(self):
        self.salt = SALT_START
        self.power = True

        # Persistent TDS value
        self.tds = 120

    def read(self):
        # Salt slowly decreases
        self.salt = max(0, self.salt - random.uniform(0, 0.2))

        # TDS slowly increases over time
        self.tds = min(350, self.tds + random.uniform(0, 3))

        data = {
            "flow": 0 if random.random() < 0.1 else round(random.uniform(5, 20), 2),
            "pressure": round(random.uniform(0.5, 5), 2),
            "salt": round(self.salt, 2),
            "tds": round(self.tds, 2),
            "power": self.power
        }

        return data

    def regenerate(self):
        """
        Simulate regeneration.
        """
        self.salt = max(0, self.salt - 10)
        self.tds = 120