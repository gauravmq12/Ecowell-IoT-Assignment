from enum import Enum


class DeviceState(Enum):
    IDLE = "IDLE"
    MONITORING = "MONITORING"
    REGENERATION_REQUIRED = "REGENERATION_REQUIRED"
    REGENERATION_RUNNING = "REGENERATION_RUNNING"
    FAULT = "FAULT"


class StateMachine:

    def __init__(self):
        self.state = DeviceState.IDLE

    def update(self, sensor):

        previous_state = self.state

        if self.state == DeviceState.REGENERATION_RUNNING:
            return previous_state, self.state

        if not sensor["power"]:
            self.state = DeviceState.IDLE

        elif sensor["pressure"] < 1:
            self.state = DeviceState.FAULT

        elif sensor["salt"] < 20 or sensor["tds"] > 250:
            self.state = DeviceState.REGENERATION_REQUIRED

        else:
            self.state = DeviceState.MONITORING

        return previous_state, self.state
    
    def start_regeneration(self):
        self.state = DeviceState.REGENERATION_RUNNING

    def complete_regeneration(self):
        self.state = DeviceState.MONITORING