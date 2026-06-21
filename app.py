import streamlit as st
import matplotlib.pyplot as plt
import time
from datetime import datetime

# --------------------------------
# PAGE CONFIG
# --------------------------------

st.set_page_config(
    page_title="AI Scheduler",
    layout="wide"
)

# --------------------------------
# CUSTOM STYLING
# --------------------------------

st.markdown("""
<style>

.big-font {
    font-size:35px !important;
    font-weight:bold;
    color:cyan;
}

div.stButton > button {
    width:100%;
    border-radius:10px;
    height:3em;
    font-size:16px;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------
# LOGIN SYSTEM
# --------------------------------

st.sidebar.title("Login")

username = st.sidebar.text_input("Username")
password = st.sidebar.text_input("Password", type="password")

if username != "admin" or password != "1234":
    st.warning("Please login using correct credentials")
    st.stop()

# --------------------------------
# CURRENT TIME
# --------------------------------

current_time = datetime.now().strftime("%H:%M:%S")

st.write(f"Current Time: {current_time}")

# --------------------------------
# INITIAL TASKS
# --------------------------------

tasks = [
    {
        "name": "Chatbot Request",
        "priority": 3,
        "time": 2,
        "status": "Running"
    },

    {
        "name": "Image Classification",
        "priority": 2,
        "time": 5,
        "status": "Pending"
    },

    {
        "name": "NLP Analysis",
        "priority": 1,
        "time": 3,
        "status": "Completed"
    }
]

# --------------------------------
# SERVERS
# --------------------------------

servers = [
    {
        "name": "GPU Server 1",
        "load": 0,
        "status": "Active",
        "health": "Good"
    },

    {
        "name": "GPU Server 2",
        "load": 0,
        "status": "Active",
        "health": "Good"
    },

    {
        "name": "CPU Server 1",
        "load": 0,
        "status": "Active",
        "health": "Good"
    },

    {
        "name": "TPU Server",
        "load": 0,
        "status": "Active",
        "health": "Good"
    }
]

# --------------------------------
# TITLE
# --------------------------------

st.markdown(
    '<p class="big-font">AI-Powered Task Scheduling Dashboard</p>',
    unsafe_allow_html=True
)

st.markdown("---")

# --------------------------------
# DASHBOARD METRICS
# --------------------------------

total_execution = sum(task["time"] for task in tasks)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Tasks", len(tasks))

col2.metric("Total Servers", len(servers))

col3.metric(
    "Total Execution Time",
    total_execution
)

col4.metric(
    "Active Servers",
    len(servers)
)

# --------------------------------
# EFFICIENCY SCORE
# --------------------------------

efficiency = 100 - (
    sum(server["load"] for server in servers)
)

st.metric(
    "System Efficiency Score",
    f"{efficiency}%"
)

st.markdown("---")

# --------------------------------
# USER INPUT FORM
# --------------------------------

st.sidebar.header("Add New Task")

task_name = st.sidebar.text_input("Task Name")

priority = st.sidebar.selectbox(
    "Priority",
    [1, 2, 3]
)

execution_time = st.sidebar.number_input(
    "Execution Time",
    min_value=1,
    max_value=10,
    value=2
)

status = st.sidebar.selectbox(
    "Task Status",
    ["Pending", "Running", "Completed"]
)

# --------------------------------
# SCHEDULING ALGORITHM
# --------------------------------

algorithm = st.sidebar.selectbox(
    "Scheduling Algorithm",
    ["Greedy", "Round Robin"]
)

# --------------------------------
# ADD TASK BUTTON
# --------------------------------

if st.sidebar.button("Add Task"):

    tasks.append({
        "name": task_name,
        "priority": priority,
        "time": execution_time,
        "status": status
    })

    st.sidebar.success("Task Added Successfully!")

# --------------------------------
# SEARCH TASK
# --------------------------------

st.header("Search Tasks")

search = st.text_input("Search Task Name")

filtered_tasks = [
    task for task in tasks
    if search.lower() in task["name"].lower()
]

# --------------------------------
# SORT TASKS
# --------------------------------

tasks.sort(
    key=lambda x: x["priority"],
    reverse=True
)

# --------------------------------
# TASK ASSIGNMENTS
# --------------------------------

st.header("Task Assignments")

rr_index = 0

for task in tasks:

    # GREEDY ALGORITHM

    if algorithm == "Greedy":

        selected_server = min(
            servers,
            key=lambda x: x["load"]
        )

    # ROUND ROBIN

    else:

        selected_server = servers[
            rr_index % len(servers)
        ]

        rr_index += 1

    selected_server["load"] += task["time"]

    # SERVER HEALTH

    if selected_server["load"] > 10:
        selected_server["health"] = "Critical"

    elif selected_server["load"] > 5:
        selected_server["health"] = "Moderate"

    else:
        selected_server["health"] = "Good"

    # PRIORITY COLORS

    if task["priority"] == 3:

        st.error(
            f'HIGH Priority → {task["name"]} assigned to {selected_server["name"]}'
        )

    elif task["priority"] == 2:

        st.warning(
            f'MEDIUM Priority → {task["name"]} assigned to {selected_server["name"]}'
        )

    else:

        st.success(
            f'LOW Priority → {task["name"]} assigned to {selected_server["name"]}'
        )

    # STATUS

    st.write(f'Status: {task["status"]}')

    # EXECUTION SIMULATION

    progress = st.progress(0)

    for percent in range(100):
        time.sleep(0.005)
        progress.progress(percent + 1)

st.markdown("---")

# --------------------------------
# SERVER LOADS
# --------------------------------

st.header("Server Loads")

server_names = []
server_loads = []

for server in servers:

    st.write(
        f'{server["name"]} → Load: {server["load"]}'
    )

    st.write(
        f'Status: {server["status"]}'
    )

    st.write(
        f'Health: {server["health"]}'
    )

    # PREDICTED LOAD

    predicted_load = server["load"] + 2

    st.write(
        f'Predicted Future Load: {predicted_load}'
    )

    server_names.append(server["name"])
    server_loads.append(server["load"])

st.markdown("---")

# --------------------------------
# AI RECOMMENDATIONS
# --------------------------------

st.header("AI Recommendations")

for server in servers:

    if server["load"] > 8:

        st.warning(
            f'{server["name"]} is overloaded. Consider adding more resources.'
        )

    else:

        st.success(
            f'{server["name"]} is operating efficiently.'
        )

st.markdown("---")

# --------------------------------
# SMART SCHEDULING INSIGHTS
# --------------------------------

st.header("Smart Scheduling Insights")

for server in servers:

    if server["load"] > 10:

        st.error(
            f'{server["name"]} is critically overloaded. AI recommends task redistribution.'
        )

    elif server["load"] > 5:

        st.warning(
            f'{server["name"]} has moderate load. Monitor resource usage.'
        )

    else:

        st.success(
            f'{server["name"]} is performing optimally.'
        )

st.markdown("---")

# --------------------------------
# BAR GRAPH
# --------------------------------

st.header("Server Load Distribution")

fig, ax = plt.subplots()

ax.bar(server_names, server_loads)

ax.set_xlabel("Servers")
ax.set_ylabel("Load")
ax.set_title("Server Load Distribution")

st.pyplot(fig)

# --------------------------------
# PIE CHART
# --------------------------------

st.header("Server Usage Percentage")

fig2, ax2 = plt.subplots()

ax2.pie(
    server_loads,
    labels=server_names,
    autopct='%1.1f%%'
)

ax2.set_title("Server Utilization")

st.pyplot(fig2)

st.markdown("---")

# --------------------------------
# TASK TABLE
# --------------------------------

st.header("Task Details")

st.table(filtered_tasks)

st.markdown("---")

# --------------------------------
# DOWNLOAD REPORT
# --------------------------------

st.download_button(
    label="Download Task Report",
    data=str(tasks),
    file_name="task_report.txt",
    mime="text/plain"
)

st.markdown("---")

# --------------------------------
# REAL-WORLD APPLICATIONS
# --------------------------------

st.header("Real-World Applications")

st.write("""
- Cloud Computing
- AI Workload Distribution
- ML Inference Scheduling
- Data Center Resource Management
- Distributed AI Systems
- Smart Resource Optimization
""")

st.markdown("---")

# --------------------------------
# SYSTEM WORKFLOW
# --------------------------------

st.header("System Workflow")

st.write("""
User Input
↓
Task Scheduler
↓
Priority Analyzer
↓
Server Allocation
↓
Load Balancer
↓
Graphs & Analytics
""")

st.markdown("---")

# --------------------------------
# AIML INFO
# --------------------------------

st.info(
    "This system simulates intelligent AI workload optimization in distributed computing environments."
)

st.markdown("---")

# --------------------------------
# FOOTER
# --------------------------------

st.caption("Developed for AIML Micro Project")