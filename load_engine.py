class LoadEngine:

    def process(self, appliances):
        E_day = E_night = E_24 = 0
        P_day = P_night = P_24 = 0

        max_surge_load = 0

        for a in appliances:
            energy = a.power * a.hours * a.duty_cycle

            if a.category == "day":
                E_day += energy
                P_day += a.power

            elif a.category == "night":
                E_night += energy
                P_night += a.power

            else:
                E_24 += energy
                P_24 += a.power

            if a.power * a.surge_factor > max_surge_load:
                max_surge_load = a.power * a.surge_factor

        P_base = P_day + P_night + P_24

        return {
            "E_day": E_day,
            "E_night": E_night,
            "E_24": E_24,
            "P_day": P_day,
            "P_night": P_night,
            "P_24": P_24,
            "P_base": P_base,
            "P_total": P_base + max_surge_load,
            "max_surge": max_surge_load
        }