lamp = {
    "name": "Living Room Lamp",
    "on": False,
    "power": 12
}

print(lamp["name"])
print(lamp["on"])

lamp["on"] = True
lamp["room"] = "Living room"
lamp["power"] = 15

print(lamp)

print('')
print("===========")
print('')

if "brightness" in lamp:
    print("Brightness exists!")
else:
    print("Brightness does not exist!")
    
print(lamp.get("brightness", 100))

lamp["brightness"] = 75

print(lamp.get("brightness"))

print('')
print("===========")
print('')

removed = lamp.pop("brightness")

print("Removed value:", removed)

if "brightness" in lamp:
    print("Brightness exists!")
else:
    print("Brightness was removed!")

print('')
print("======================")
print('')

devices = {
    "lamp": True,
    "computer": False,
    "television": True,
    "refrigerator": True
}

for device in devices:
    print(device)

if "lamp" in devices and "air_conditioner" in devices:
    
    print("devices lamp and air conditioner exist!")

elif "lamp" in devices and "air_conditioner" not in devices:

    print("Only lamp exists!")

elif "lamp" not in devices and "air_conditioner" in devices:

    print("Only air conditioner exists!")

else:
    print("None exists!")

devices["speaker"] = False

print(devices.keys())

print('')
print("===========")
print('')

on = 0
off = 0

for device, status in devices.items():

    if status:
        display_status = "ON"
    else:
        display_status = "OFF"

    print(f"{device}: {display_status}")

    if status:   # -> True
        on += 1
    else:
        off += 1

print("Turned on devices:", on)
print("Turned off devices:", off)

print('')
print("======================")
print('')

devices = {
    "lamp": {
        "on": False,
        "power": 12
    },
    "computer": {
        "on": True,
        "power": 150
    }
}

for name, device in devices.items():
    print("Device:", name)

    if device["on"]:

        display_status = "ON"

    else:

        display_status = "OFF"

    print("Status", display_status)
    print(f"Power: {device['power']}W")
    print('')