#!/usr/bin/env python3

# Necessary libraries
from automation_helper import command_wrapper

# Status report commands
commands = [
    "show int status | i connected",
    "show env all",
    "show interfaces counters errors",
]

# Switch Connection Object
devices = [
    {
        "device_type": "cisco_ios",
        "host": "10.0.20.4",
        "username": "cisco",
        "password": "cisco",
        "secret": "cisco"
    },
]

# Runtime variables
output = []

# Establish connection
for device in devices:
    output = command_wrapper.execute_commands(device,commands)

for line in output:
    print(line)
