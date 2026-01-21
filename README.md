# Smart Traffic Control Simulation 🚦

## Overview
This project simulates a **smart traffic signal system** using Python (Streamlit) and HTML/JS visualization.  
It compares a **Fixed Traffic Signal** strategy with an **Adaptive A* Signal** strategy with a fairness rule to reduce waiting vehicles and optimize traffic flow.

---

## Features

- **Fixed Signal Strategy**: Cyclically rotates signals without considering congestion.
- **A* Adaptive Signal Strategy**: Selects the most congested lane dynamically, with a fairness rule to prevent starvation.
- **Interactive Simulation**: 
  - Streamlit UI with lane-wise vehicle counts and active signals.
  - Graphical comparison of waiting vehicles per cycle.
- **HTML + JS Visualization**:
  - Animated + intersection showing moving cars and traffic lights.
  - Interactive cycle-based simulation.

---

## Project Structure

Smart-Traffic-Control-Simulation/
│
├── smarttrafficui.py # Streamlit interactive simulation
├── index.html # + Intersection visualization
├── style.css # Optional CSS for HTML visualization
├── script.js # Optional JS for HTML visualization
├── README.md # Project overview and instructions
├── screenshot1.png # Streamlit UI screenshot
├── screenshot2.png # HTML Visualization screenshot

yaml
Copy code

---

## How to Run

### **1. Streamlit Version**
1. Ensure Python 3.x is installed.
2. Install dependencies:

    pip install streamlit matplotlib

### **2. HTML + JS Version**
Open index.html in a web browser.

Click Next Cycle to simulate one cycle at a time.

Observe cars moving through the + intersection and traffic light changes.

💡 Cars vanish after passing the intersection, and traffic lights show which lane is green/red.



## Performance Evaluation
1. Fixed signals result in longer waiting queues.

2. A* adaptive signals clear more vehicles in fewer cycles.

3. Fairness ensures no lane waits too long

