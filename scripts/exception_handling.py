import logging
import json

logging.basicConfig(filename = "automation.log", filemode = "a", level = logging.INFO, format = "%(asctime)s %(levelname)s %(message)s")

logging.info("Script started.")

logging.warning("Example warning - device unreachable.")

def load_switch_data(file_path):
    try:
        with open(file_path) as f:
            return json.load(f)
    except FileNotFoundError:
        logging.error(f"File not found: {file_path}")
        return None
    except json.JSONDecodeError:
        logging.error(f"invalid JSON in file: {file_path}")
        return None

def summary(device):
    if device is None:
        return "No device data available."
    return f"{device['hostname']} {device['vendor']} at {device['ip']} - {len(device['interfaces'])} interfaces"


switch1 = load_switch_data("../data_formats/switch.json")
print(summary(switch1))

switch2 = load_switch_data("../data_formats/switch2.json")
print(summary(switch2))