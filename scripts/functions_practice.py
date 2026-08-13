def greet_engineer():
    return "Automation starts today."

def describe_interface(name, status="unknown"):
    return f"The interface '{name}' is currently {status}."

import json

def load_switch_data(file_path):
    with open(file_path) as file:
        return json.load(file)


data = load_switch_data("../data_formats/switch.json")


print(greet_engineer())
print(describe_interface("GigabitEthernet0/1", "up"))
print(describe_interface("GigabitEthernet0/2"))
print(data["hostname"], data["vendor"])
