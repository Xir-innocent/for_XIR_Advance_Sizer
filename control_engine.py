class ControllerEngine:

    def size(self, P_solar, V_sys):
        I = P_solar / V_sys
        return 1.25 * I