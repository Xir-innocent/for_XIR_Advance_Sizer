import streamlit as st
from main import run_xir_design
from models.input_model import Appliance, SystemInput

st.set_page_config(page_title="XIR Solar Sizer", layout="wide")

# -------------------------------
# HEADER
# -------------------------------
st.title("⚡ XIR Intelligent Solar Design System")
st.markdown("Design optimized solar systems with engineering precision.")

# -------------------------------
# SIDEBAR INPUTS
# -------------------------------
st.sidebar.header("System Configuration")

battery_type = st.sidebar.selectbox(
    "Battery Type",
    ["lithium", "tubular", "gel"]
)

backup_hours = st.sidebar.number_input("Backup Hours", 1, 24, 12)

load_drop = st.sidebar.number_input("Load to Drop at Night (W)", 0.0, 10000.0, 0.0)

panel_rating = st.sidebar.number_input("Panel Rating (W)", 100, 700, 550)

location_psh = st.sidebar.number_input("Peak Sun Hours (PSH)", 3.0, 6.5, 4.5)

# -------------------------------
# APPLIANCE INPUT
# -------------------------------
st.subheader("Appliance Load Input")

if "appliances" not in st.session_state:
    st.session_state.appliances = []

with st.form("add_appliance"):
    col1, col2, col3, col4 = st.columns(4)

    name = col1.text_input("Appliance Name")
    power = col2.number_input("Power (W)", 0.0)
    hours = col3.number_input("Hours/Day", 0.0)
    category = col4.selectbox("Category", ["day", "night", "24h"])

    col5, col6 = st.columns(2)
    surge = col5.selectbox("Surge Factor", [1,2,3,4,5])
    duty = col6.number_input("Duty Cycle", 0.0, 1.0, 1.0)

    submitted = st.form_submit_button("Add Appliance")

    if submitted:
        st.session_state.appliances.append(
            Appliance(name, power, hours, category, surge, duty)
        )

# Display appliances
st.subheader("Added Appliances")

for a in st.session_state.appliances:
    st.write(f"{a.name} | {a.power}W | {a.hours}h | {a.category}")

# -------------------------------
# RUN CALCULATION
# -------------------------------
if st.button("⚡ Run XIR Design"):

    system_input = SystemInput(
        appliances=st.session_state.appliances,
        load_drop=load_drop,
        backup_hours=backup_hours,
        battery_type=battery_type,
        panel_rating=panel_rating,
        location_psh=location_psh,
        cable_length=10
    )

    result = run_xir_design(system_input)

    # -------------------------------
    # OUTPUT SECTION
    # -------------------------------
    st.success("Design Completed")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("Inverter")
        st.write(f"Power: {round(result['inverter']['inverter_power'],2)} W")
        st.write(f"Voltage: {result['inverter']['system_voltage']} V")

    with col2:
        st.subheader("Battery")
        st.write(f"Energy: {round(result['battery']['battery_energy'],2)} Wh")
        st.write(f"Capacity: {round(result['battery']['battery_ah'],2)} Ah")

    with col3:
        st.subheader("Solar")
        st.write(f"Power: {round(result['solar']['solar_power'],2)} W")
        st.write(f"Panels: {result['solar']['panel_count']}")

    st.subheader("Charge Controller")
    st.write(f"{round(result['controller'],2)} A")

    st.subheader("System Status")
    st.write(result["validation"]["status"])

    if result["validation"]["issues"]:
        st.warning(result["validation"]["issues"])