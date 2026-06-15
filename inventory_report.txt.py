# Build a list of your Homelab devices and query them


devices = ['R1', 'SW1', 'SW2', 'FW1', 'WAP1']
print(devices)
print(devices[3])
print(devices[2])
print(devices[1])
print(devices[0])

inventory = {
    'R1': {"ip": "192.168.1.1", "up": True},
    'SW1': {"ip": "192.168.1.2", "up": True},
    'SW2': {"ip": "192.168.1.3", "up": True},
    'FW1': {"ip": "192.168.1.4", "up": False},
    'WAP1':{"ip": "192.168.1.5", "up": True},
}

for name, info in inventory.items():
    status = "UP" if info["up"] else "DOWN"
    print(f"{name} | {info['ip']} | {status}")
  
with open("inventory_report.txt", "w") as f:
    for name, info in inventory.items():
        status = "UP" if info["up"] else "DOWN"
        f.write(f"{name} | {info['ip']} | {status}\n")

print("Report saved.")
