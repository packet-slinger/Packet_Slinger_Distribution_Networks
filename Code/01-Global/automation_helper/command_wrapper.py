from pydoc import doc

from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoAuthenticationException, NetmikoTimeoutException


def execute_commands(device, commands):
    """Execute commands on a network device.

    Args:
        device: Network device on which to execute the commands
        commands: List of commands to run on the device

    Returns:
        List of the text output for each command run
    """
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
