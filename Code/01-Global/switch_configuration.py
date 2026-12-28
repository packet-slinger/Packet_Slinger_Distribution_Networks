#!/usr/bin/env python3

# Necessary libraries
from automation_helper import command_wrapper
import getpass

# Status report commands
commands = [
    "interface Fa0",
    "description PHYSICAL_MGMT_PORT"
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
output = command_wrapper.configure_devices(devices,commands)

for line in output:
    print(line)
