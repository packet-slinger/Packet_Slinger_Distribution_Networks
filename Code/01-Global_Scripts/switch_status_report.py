#!/usr/bin/env python3

# Necessary libraries
from automation_helper import command_wrapper
import getpass

# Status report commands
commands = [
    "show int status | i connected",
    "show env all",
    "show interfaces counters errors",
]

device_passwd = getpass.getpass("Enter the device login password: ")
enable_passwd = getpass.getpass("Enter the enable secret: ")

# Switch Connection Object
devices = [
    {
        "device_type": "cisco_ios",
        "host": "10.0.20.4",
        "username": "cisco",
        "password": device_passwd,
        "secret": enable_passwd,
    },
    {
        "device_type": "cisco_ios",
        "host": "10.0.20.5",
        "username": "cisco",
        "password": device_passwd,
        "secret": enable_passwd,
    },
]

# Runtime variables
output = []

# Establish connection
output = command_wrapper.execute_commands(devices,commands)

for line in output:
    print(line)
