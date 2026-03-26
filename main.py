from engines.load_engine import LoadEngine
from engines.inverter_engine import InverterEngine
from engines.battery_engine import BatteryEngine
from engines.solar_engine import SolarEngine
from engines.controller_engine import ControllerEngine
from engines.validation_engine import ValidationEngine


def run_xir_design(system_input):

    load = LoadEngine().process(system_input.appliances)

    inverter = InverterEngine().size(load["P_total"])

    battery = BatteryEngine().size(
        load["P_night"],
        load["P_24"],
        system_input.load_drop,
        system_input.backup_hours,
        system_input.battery_type,
        inverter["system_voltage"]
    )

    solar = SolarEngine().size(
        load["E_day"],
        load["E_24"],
        battery["battery_energy"],
        load["P_day"] + load["P_24"],
        system_input.location_psh,
        system_input.panel_rating
    )

    controller = ControllerEngine().size(
        solar["solar_power"],
        inverter["system_voltage"]
    )

    validation = ValidationEngine().validate({
        **solar,
        **battery
    })

    return {
        "load": load,
        "inverter": inverter,
        "battery": battery,
        "solar": solar,
        "controller": controller,
        "validation": validation
    }