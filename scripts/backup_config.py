from netmiko import ConnectHandler
from datetime import datetime

import logging

logging.basicConfig(filename = "backup.log", filemode = "a", level = logging.INFO, format = "%(asctime)s %(levelname)s %(message)s")

devices = [{"device_type": "cisco_ios", "host": "192.168.1.101", "username": "zain", "password": "cisco123!"}, {"device_type": "cisco_ios", "host": "192.168.1.102", "username": "zain", "password": "cisco123!"}]

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

for device in devices:
    try:
        connection = ConnectHandler(**device)
        print(f"Connected to {device['host']}")
        
        config_output = connection.send_command("show running-config")

        filename = f"{device['host']}_backup_{timestamp}.cfg"

        with open(filename, "w") as f:
            f.write(config_output)
            print(f"Backup of {device['host']} saved to {filename}")

        logging.info(f"Backup of {device['host']} saved to {filename}")

        connection.disconnect()
        print(f"{device['host']} is disconnected")
        logging.info(f"{device['host']} is disconnected")

    except Exception as e:
        print(f"Failed to connect to {device['host']}: {e}")
        logging.error(f"Failed to connect to {device['host']}: {e}")


