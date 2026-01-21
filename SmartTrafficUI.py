# Save as traffic_ui_cycle.py
# Run using: streamlit run SmartTrafficUI.py

import streamlit as st
import matplotlib.pyplot as plt
import random
import time

st.title("🚦 Smart Traffic Control Simulation (A*)")

# ------------------------------------------
# INITIAL TRAFFIC CONDITIONS
# ------------------------------------------
lanes_fixed = [20, 8, 15, 9]
lanes_astar = [20, 8, 15, 9]

last_green_cycle = [0, 0, 0, 0]  # Store last cycle number each lane got green


time_steps = st.slider("Select Number of Cycles", 5, 30, 15)
waiting_fixed = []
waiting_astar = []

directions = ['North', 'South', 'East', 'West']

if st.button("Start Simulation"):

    for t in range(time_steps):
        st.subheader(f"⏱ Cycle {t + 1}")

        # ---------- DYNAMIC INCOMING CARS ----------
        incoming = [random.randint(1, 6) for _ in range(4)]

        # Display current traffic before signal
        st.write(
            f"**Current Traffic Before Signal:** North: {lanes_astar[0]}, South: {lanes_astar[1]}, East: {lanes_astar[2]}, West: {lanes_astar[3]}")

        # Display incoming cars
        st.write(
            f"**Incoming Cars for this Cycle:** North: {incoming[0]}, South: {incoming[1]}, East: {incoming[2]}, West: {incoming[3]}")

        # ---------- FIXED SIGNAL ----------
        fixed_lane = t % 4
        lanes_fixed = [lanes_fixed[i] + incoming[i] for i in range(4)]
        cleared_fixed = int(lanes_fixed[fixed_lane] * 0.30)
        lanes_fixed[fixed_lane] = max(0, lanes_fixed[fixed_lane] - cleared_fixed)
        waiting_fixed.append(sum(lanes_fixed))

        # ---------- A* SIGNAL with Fairness Rule ----------
        lanes_astar = [lanes_astar[i] + incoming[i] for i in range(4)]

        # Step 1: Choose lane with highest congestion
        priority_lane = lanes_astar.index(max(lanes_astar))

        # Step 2: Fairness condition → if a lane is waiting too long, force its turn
        FAIR_WAIT_LIMIT = 3
        fair_lane = None

        for i in range(4):
            if (t + 1) - last_green_cycle[i] > FAIR_WAIT_LIMIT:
                fair_lane = i
                break

        # Final chosen lane
        selected_lane = fair_lane if fair_lane is not None else priority_lane

        # Remove cars from chosen lane
        cleared_astar = int(lanes_astar[selected_lane] * 0.40)
        lanes_astar[selected_lane] = max(0, lanes_astar[selected_lane] - cleared_astar)
        waiting_astar.append(sum(lanes_astar))

        # Update last green cycle
        last_green_cycle[selected_lane] = t + 1

        # ---------- DISPLAY LANE STATUS ----------
        cols = st.columns(4)
        for i, col in enumerate(cols):
            color = "green" if i == selected_lane else "red"

            col.markdown(
                f"<div style='padding:10px;text-align:center;background-color:{color};color:white;'>"
                f"{directions[i]}<br>{lanes_astar[i]} cars</div>",
                unsafe_allow_html=True
            )

        # Display cleared cars and waiting cars
        st.write(f"Cars cleared by Fixed Signal: {cleared_fixed}")
        st.write(f"Total Waiting after Fixed Signal: {waiting_fixed[-1]}")
        st.write(f"Cars cleared by A*: {cleared_astar}")
        st.write(f"Total Waiting after A*: {waiting_astar[-1]}")
        st.markdown("---")

        time.sleep(0.5)  # Small delay to visualize each cycle

    # ---------- PLOTTING RESULTS ----------
    st.subheader("Traffic Congestion Graph")
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(range(time_steps), waiting_fixed, label="Fixed Traffic Signal", linewidth=3)
    ax.plot(range(time_steps), waiting_astar, label="A* Smart Signal", linewidth=3)
    ax.set_xlabel("Time (Cycles)")
    ax.set_ylabel("Total Waiting Cars")
    ax.set_title("Fixed Traffic Signal vs A* Smart Signal")
    ax.legend()
    ax.grid(True)
    st.pyplot(fig)


