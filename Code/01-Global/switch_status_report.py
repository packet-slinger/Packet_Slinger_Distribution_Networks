#!/usr/bin/env python3

# Necessary libraries
from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoAuthenticationException, NetmikoTimeoutException

def execute_commands(device, commands):
    output = []

    try:
        conn = ConnectHandler(**device)
        conn.enable()

        for command in commands:
            res = conn.send_command(command)
            output.append(res)

        conn.disconnect()

    except NetmikoTimeoutException:
        print(f"[!] Device {device['ip']} not reachable!")
    except NetmikoAuthenticationException:
        print(f"Authentication failed for {device['ip']}")

    return output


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

# Establish connection
for device in devices:
    output = execute_commands(device,commands)

for line in output:
    print(line)
