from device import NetworkDevice
import json

switch1 = NetworkDevice("SW-1", "192.168.1.100", "cisco")
switch1.add_interface("Gi0/1", "Up")
switch1.add_interface("Gi0/2", "Down") 
print(switch1.summary())

switch2 = load_switch_data("../data_formats/switch.json")

print(switch2)