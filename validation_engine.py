class ValidationEngine:

    def validate(self, data):
        checks = []

        if data["solar_power"] <= 0:
            checks.append("Invalid solar size")

        if data["battery_energy"] <= 0:
            checks.append("Invalid battery size")

        return {
            "status": "OK" if not checks else "NOT OPTIMAL",
            "issues": checks
        }