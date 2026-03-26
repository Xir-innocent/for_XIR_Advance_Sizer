class SolarEngine:

    def size(self, E_day, E_24, C_battery, P_day_total, PSH, panel_rating):
        eta = 0.75

        E_solar = E_day + (E_24 / 2) + C_battery
        E_adj = E_solar / eta

        P_array = E_adj / PSH

        P_charge = C_battery / 4

        P_final = max(P_array, P_charge + P_day_total)

        panels = int(-(-P_final // panel_rating))  # ceil

        return {
            "solar_power": P_final,
            "panel_count": panels
        }