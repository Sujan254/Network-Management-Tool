def read_devices(filename):
    devices = {}

    with open(filename, "r") as file:
        for line in file:
            data = line.strip().split(", ")
            index = data[0]

            devices[index] = {
                "device_name": data[1],
                "location": data[2],
                "status": data[3],
                "cpu": int(data[4]),
                "memory": int(data[5])
            }

    return devices