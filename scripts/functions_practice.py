from device import NetworkDevice

def greet_engineer():
    return "Automation starts today."

def describe_interface(name, status="unknown"):
    return f"The interface '{name}' is currently {status}."

import json

def load_switch_data(file_path):
    with open(file_path) as file:
        return json.load(file)


SW1 = load_switch_data("../data_formats/switch.json")

switch1 = NetworkDevice(SW1["hostname"], SW1["ip"], SW1["vendor"])

for interface in SW1["interfaces"]:
    switch1.add_interface(interface["name"], interface["status"])

print(switch1.summary())