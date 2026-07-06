import time
from sensors import Sensors
from state_machine import StateMachine
from events import EventLogger
from telemetry import send, get_command, acknowledge_command
from safety import SafetyChecker

sensor = Sensors()
machine = StateMachine()
logger = EventLogger()
checker = SafetyChecker()

print("===================================")
print(" Ecowell Water Softener Simulator")
print("===================================\n")

while True:
    data = sensor.read()
    previous_state, current_state = machine.update(data)

    if previous_state != current_state:
        logger.log(
            f"STATE CHANGED: {previous_state.value} -> {current_state.value}"
        )

    if data["salt"] < 20:
        logger.log("LOW SALT")

    if data["tds"] > 250:
        logger.log("HIGH TDS")

    if data["pressure"] < 1:
        logger.log("LOW PRESSURE")

    if data["flow"] == 0:
        logger.log("NO WATER FLOW")

    print(f"State     : {current_state.value}")

    print(f"Flow      : {data['flow']} L/min")
    print(f"Pressure  : {data['pressure']} bar")
    print(f"Salt      : {data['salt']} %")
    print(f"TDS       : {data['tds']} ppm")
    print(f"Power     : {'ON' if data['power'] else 'OFF'}")

    print("-" * 40)

    telemetry = {
        "state": current_state.value,
        "flow": data["flow"],
        "pressure": data["pressure"],
        "salt": data["salt"],
        "tds": data["tds"],
        "power": data["power"]
    }

    send(telemetry)

    command = get_command()

    if command == "START_REGENERATION":

        logger.log("Remote regeneration command received.")

        allowed, reason = checker.can_regenerate(data)

        if allowed:

            logger.log("Safety checks passed.")

            machine.start_regeneration()

        else:

            logger.log(f"Regeneration blocked: {reason}")

        acknowledge_command()

    if machine.state.value == "REGENERATION_RUNNING":

        logger.log("Regeneration started.")

        for i in range(10):
            print(f"Regenerating... {i + 1}/10")
            time.sleep(1)

        logger.log("Regeneration completed.")

        sensor.regenerate()
        machine.complete_regeneration()

    time.sleep(1)