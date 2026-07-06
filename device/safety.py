class SafetyChecker:

    def can_regenerate(self, sensor):

        if not sensor["power"]:
            return False, "Power is OFF"

        if sensor["pressure"] < 1:
            return False, "Pressure too low"

        if sensor["salt"] < 20:
            return False, "Salt level too low"

        return True, "Safe"