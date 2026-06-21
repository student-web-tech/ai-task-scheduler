from tasks import tasks, servers

# Sort tasks based on priority
tasks.sort(key=lambda x: x["priority"], reverse=True)

# Assign tasks
for task in tasks:

    # Find server with minimum load
    selected_server = min(servers, key=lambda x: x["load"])

    # Assign task
    selected_server["load"] += task["time"]

    print(f'{task["name"]} assigned to {selected_server["name"]}')