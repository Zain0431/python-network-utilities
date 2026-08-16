from netmiko import ConnectHandler

device = {
    'device_type': 'cisco_ios',
    'host': '192.168.1.101',
    'username': 'zain',
    'password': 'cisco123!',
}

connection = None
try:
    connection = ConnectHandler(**device)
    output = connection.send_command('show ip interface brief')
    print(output)
except Exception as e:
    print(f"An error occurred: {e}")
finally:
    if connection:
        print("Closing the connection...")
        connection.disconnect()