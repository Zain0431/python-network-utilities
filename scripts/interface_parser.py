from netmiko import ConnectHandler
import re

devices = [{"device_type": "cisco_ios", "host": "192.168.1.101", "username": "zain", "password": "cisco123!"}, {"device_type": "cisco_ios", "host": "192.168.1.102", "username": "zain", "password": "cisco123!"}]

def parse_interface_brief(raw_output):
    interfaces = []
    for line in raw_output.splitlines()[1:]:
        parts = line.split()
        if len(parts) < 6:
            continue

        if parts[4] == "administratively":
            status = f"{parts[4]} {parts[5]}"
            protocol = parts[6]
        else:
            status = parts[4]
            protocol = parts[5]

        interfaces.append({
            "interface": parts[0],
            "ip_address": parts[1],
            "status": status,
            "protocol": protocol,
        })
    return interfaces

for device in devices:
    try:
        connection = ConnectHandler(**device)
        print(f"Connected to {device['host']}")

        output = connection.send_command("show ip interface brief")
        interfaces = parse_interface_brief(output)

        for interface in interfaces:
            print(f"Interface: {interface['interface']}, IP Address: {interface['ip_address']}, Status: {interface['status']}, Protocol: {interface['protocol']}")

        connection.disconnect()
        print(f"{device['host']} is disconnected")
        
    except Exception as e:
        print(f"Failed to connect to {device['host']}: {e}")