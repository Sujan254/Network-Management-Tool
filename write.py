def update_devices(filename, devices):
    with open(filename, "w") as file:
        for key, value in devices.items():
            line = (
                key + ", " +
                value["device_name"] + ", " +
                value["location"] + ", " +
                value["status"] + ", " +
                str(value["cpu"]) + ", " +
                str(value["memory"])
            )
            file.write(line + "\n")