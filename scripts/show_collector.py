import logging

logging.basicConfig(filename = "automation.log", filemode = "a", level = logging.INFO, format = "%(asctime)s %(levelname)s %(message)s")

from netmiko import ConnectHandler

devices = [{"device_type": "cisco_ios", "host": "192.168.1.101", "username": "zain", "password": "cisco123!"}, {"device_type": "cisco_ios", "host": "192.168.1.102", "username": "zain", "password": "cisco123!"}]

commands = ["show version", "show ip interface brief", "show running-config"]

for device in devices:
    try: 
        connection = ConnectHandler(**device)
        print(f"Connected to {device['host']}")

        with open(f"{device['host']}_output.txt", "w") as f:
            for command in commands:
                output = connection.send_command(command)
                print(f"output of {command} on {device['host']}:")
                print(output)


                f.write(f"---{command}---\n")
                f.write(connection.send_command(command) + "\n\n")

                print(f"Output of {command} on {device['host']} written to {device['host']}_output.txt")
            print(f"{device['host']} is disconnected")
            connection.disconnect()
        
    except Exception as e:
        print(f"Failed to connect to {device['host']}: {e}")
        logging.error(f"Failed to connect to {device['host']}: {e}")
