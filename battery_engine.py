       DOD_MAP = {
    "lithium": 0.9,
    "tubular": 0.6,
    "gel": 0.5
}

class BatteryEngine:

    def size(self, P_night, P_24, load_drop, backup_hours, battery_type, V_sys):
        P_backup = (P_night + P_24) - load_drop
        P_backup = max(P_backup, 0)

        E_backup = P_backup * backup_hours

        DoD = DOD_MAP[battery_type]

        C_battery = E_backup / DoD
        Ah = C_battery / V_sys

        return {
            "backup_power": P_backup,
            "battery_energy": C_battery,
            "battery_ah": Ah
        } 