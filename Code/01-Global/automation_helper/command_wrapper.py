from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoAuthenticationException, NetmikoTimeoutException


def execute_commands(devices, commands):
    """Execute commands on specified network devices.

    Args:
        devices: Lis of devices on which to execute the commands
        commands: List of commands to run on the devices

    Returns:
        List of the text output for each command run
    """
    output = []

    for device in devices:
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

def configure_devices(devices, commands):
    """Applies specified configuration commands to a list of network devices.

    Args:
        devices: Network devices on which to execute the commands
        commands: List of commands to run on the devices

    Returns:
        Text output from the show command after changes applied
    """
    output = []
    for device in devices:
        try:
            conn = ConnectHandler(**device)
            conn.enable()

            conn.send_config_set(commands)
            res = conn.send_command("show running-config")
            output.append(res)
            conn.save_config()
            conn.disconnect()

        except NetmikoTimeoutException:
            print(f"[!] Device {device['ip']} not reachable!")
        except NetmikoAuthenticationException:
            print(f"Authentication failed for {device['ip']}")

    return output


def configure_devices_from_file(devices, file):
    """Applies commands from a specificed config file to a list of network devices.

    Args:
        devices: Network devices on which to execute the commands
        file: Config template file to be used

    Returns:
        Text output from show command after changes applied
    """
    output = []
    for device in devices:
        try:
            conn = ConnectHandler(**device)
            conn.enable()

            conn.send_config_from_file(file)
            res = conn.send_command("show running-config")
            output.append(res)
            conn.save_config()
            conn.disconnect()

        except NetmikoTimeoutException:
            print(f"[!] Device {device['ip']} not reachable!")
        except NetmikoAuthenticationException:
            print(f"Authentication failed for {device['ip']}")

    return output
