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

def configure_device(device, commands):
    """Applies specified configuration commands to a network device.

    Args:
        device: Network device on which to execute the commands
        commands: List of commands to run on the device

    Returns:
        Text output from the show command after changes applied
    """
    output = ""
    try:
        conn = ConnectHandler(**device)
        conn.enable()

        conn.send_config_set(commands)
        output = conn.send_command("show running-config")
        conn.disconnect()

    except NetmikoTimeoutException:
        print(f"[!] Device {device['ip']} not reachable!")
    except NetmikoAuthenticationException:
        print(f"Authentication failed for {device['ip']}")

    return output


def configure_device_from_file(device, file):
    """Applies commands from a specificed config file to a network device.

    Args:
        device: Network device on which to execute the commands
        file: Config template file to be used

    Returns:
        Text output from show command after changes applied
    """
    output = ""
    try:
        conn = ConnectHandler(**device)
        conn.enable()

        conn.send_config_from_file(file)
        output = conn.send_command("show running-config")
        conn.disconnect()

    except NetmikoTimeoutException:
        print(f"[!] Device {device['ip']} not reachable!")
    except NetmikoAuthenticationException:
        print(f"Authentication failed for {device['ip']}")

    return output
