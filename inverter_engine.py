class InverterEngine:

    def size(self, P_total):
        P_inv = 1.2 * P_total

        if P_inv < 1500:
            V_sys = 12
        elif P_inv < 5000:
            V_sys = 24
        else:
            V_sys = 48

        return {
            "inverter_power": P_inv,
            "system_voltage": V_sys
        }