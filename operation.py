import os
import random
from datetime import datetime



def show_devices(devices):
    print("\n" + "*" * 90)
    print(
        "| {:<5} | {:<15} | {:<15} | {:<8} | {:<8} | {:<8} |".format(
            "ID", "Device", "Location", "Status", "CPU", "Memory"
        )
    )
    print("*" * 90)

    for key, d in devices.items():
        print(
            "| {:<5} | {:<15} | {:<15} | {:<8} | {:<8} | {:<8} |".format(
                key,
                d["device_name"],
                d["location"],
                d["status"],
                d["cpu"],
                d["memory"],
            )
        )
    print("*" * 90)



def monitor_device(devices, alerts):
    """Simulate monitoring of a single device and raise health alerts."""
    show_devices(devices)
    index = input("Enter device ID to monitor: ").strip()

    if index not in devices:
        print("Invalid device ID!")
        return

    devices[index]["cpu"] = random.randint(10, 95)
    devices[index]["memory"] = random.randint(20, 95)

    device = devices[index]
    print("\nMonitoring Result:")
    print(
        f"Device: {device['device_name']}  "
        f"Location: {device['location']}  "
        f"Status: {device['status']}  "
        f"CPU: {device['cpu']}%  "
        f"Memory: {device['memory']}%"
    )

    if device["cpu"] > 80:
        msg = (
            f"High CPU on {device['device_name']} "
            f"({device['cpu']}%) – investigate."
        )
        print(f"⚠ ALERT: {msg}")
        alerts.append(("HEALTH", msg))

    if device["memory"] > 85:
        msg = (
            f"High memory on {device['device_name']} "
            f"({device['memory']}%) – possible leak."
        )
        print(f"⚠ ALERT: {msg}")
        alerts.append(("HEALTH", msg))



def add_or_update_device(devices):
    """Allow an admin to add a new device or update an existing one."""
    print("\nAdd / Update Device")
    device_id = input(
        "Enter device ID (leave empty to create next available ID): "
    ).strip()

    if not device_id:
        existing_ids = [int(i) for i in devices.keys()] if devices else [0]
        device_id = str(max(existing_ids) + 1)
        print(f"Assigned new device ID: {device_id}")

    name = input("Device name: ").strip() or "Unnamed"
    location = input("Location: ").strip() or "Unknown"
    status = input("Status (UP/DOWN): ").strip().upper() or "UP"

    try:
        cpu = int(input("Current CPU usage (%): ").strip() or "10")
        memory = int(input("Current Memory usage (%): ").strip() or "20")
    except ValueError:
        print("Invalid CPU or memory value. Device not saved.")
        return

    devices[device_id] = {
        "device_name": name,
        "location": location,
        "status": status,
        "cpu": cpu,
        "memory": memory,
    }

    print(f"Device {device_id} saved successfully.")



def auto_discover_devices(devices):
    """
    Simulate auto‑discovery by adding a few random devices.

    In a real implementation this would rely on SNMP, ping sweeps, or
    NetFlow data. Here we just generate sample devices.
    """
    print("\nRunning auto‑discovery...")
    new_devices = []

    locations = ["Texas", "New York", "California", "Virginia"]
    types = ["Router", "Switch", "Firewall", "Server"]

    for _ in range(random.randint(1, 3)):
        existing_ids = [int(i) for i in devices.keys()] if devices else [0]
        device_id = str(max(existing_ids) + 1)

        dev_type = random.choice(types)
        name = f"{dev_type}{device_id.zfill(2)}"
        location = random.choice(locations)

        devices[device_id] = {
            "device_name": name,
            "location": location,
            "status": "UP",
            "cpu": random.randint(10, 60),
            "memory": random.randint(20, 70),
        }
        new_devices.append(device_id)

    if new_devices:
        print(f"Discovered devices: {', '.join(new_devices)}")
    else:
        print("No new devices discovered.")



def backup_config(devices):
    """
    Simulate configuration backup by writing all device details
    into a timestamped file in the backups folder.
    """
    os.makedirs("backups", exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = os.path.join("backups", f"config_backup_{ts}.txt")

    with open(filename, "w") as fh:
        for dev_id, dev in devices.items():
            line = (
                f"{dev_id}, {dev['device_name']}, {dev['location']}, "
                f"{dev['status']}, {dev['cpu']}, {dev['memory']}\n"
            )
            fh.write(line)

    print(f"Configuration backup saved to {filename}")



def traffic_analysis(devices, alerts):
    """
    Perform simple NetFlow‑style traffic analysis per device.

    For each device we generate sample traffic flows (source, destination,
    bytes) and look for spikes compared to the average to represent
    behaviour anomaly detection.
    """
    print("\nTraffic Analysis (NetFlow style)")

    for key, device in devices.items():
        flows = []
        total_bytes = 0

        for _ in range(5):
            bytes_used = random.randint(10_000, 1_000_000)
            flow = {
                "src": f"10.0.{random.randint(0, 10)}.{random.randint(1, 254)}",
                "dst": f"10.1.{random.randint(0, 10)}.{random.randint(1, 254)}",
                "bytes": bytes_used,
            }
            flows.append(flow)
            total_bytes += bytes_used

        avg_bytes = total_bytes / len(flows)
        max_flow = max(flows, key=lambda f: f["bytes"])

        print(
            f"\nDevice {key} ({device['device_name']} - {device['location']}):"
        )
        print(f"  Total flows: {len(flows)}, Avg bytes: {int(avg_bytes)}")
        print(
            "  Top talker: {src} -> {dst}, {bytes} bytes".format(
                **max_flow
            )
        )

        if max_flow["bytes"] > avg_bytes * 3:
            msg = (
                f"Traffic spike on {device['device_name']} from "
                f"{max_flow['src']} to {max_flow['dst']}."
            )
            print("  ⚠ Anomalous traffic spike detected.")
            alerts.append(("TRAFFIC", msg))
        else:
            print("  Traffic pattern appears normal.")



def security_check(devices, alerts):
    """
    Run a basic security posture check per device.

    - Simulates open port scans.
    - Simulates failed login correlation.
    - Flags insecure services and high resource usage.
    """
    print("\nSecurity Check")

    all_ports = [22, 23, 80, 443, 8080, 3306, 3389]
    insecure_ports = {23, 3389}  # Telnet, exposed RDP

    for key, device in devices.items():
        open_ports = random.sample(all_ports, k=random.randint(2, 5))
        failed_logins = random.randint(0, 15)

        print(
            f"\nDevice {key} ({device['device_name']} - {device['location']}):"
        )
        print(f"  Status: {device['status']}")
        print(f"  Simulated open ports: {sorted(open_ports)}")
        print(f"  Failed login attempts (last hour): {failed_logins}")

        problems = False

        if insecure_ports.intersection(open_ports):
            problems = True
            msg = (
                f"Insecure service exposed on {device['device_name']} "
                f"ports {sorted(insecure_ports.intersection(open_ports))}."
            )
            print(
                "  ⚠ Insecure service detected (e.g., Telnet/RDP). "
                "Consider disabling or restricting access."
            )
            alerts.append(("SECURITY", msg))

        if failed_logins > 5:
            problems = True
            msg = (
                f"Multiple failed logins ({failed_logins}) detected on "
                f"{device['device_name']} – possible brute‑force attack."
            )
            print("  ⚠ Failed login correlation alert.")
            alerts.append(("SECURITY", msg))

        if device["cpu"] > 85 or device["memory"] > 90:
            problems = True
            msg = (
                f"High resource usage on {device['device_name']} "
                f"(CPU {device['cpu']}%, MEM {device['memory']}%)."
            )
            print(
                "  ⚠ High resource usage – could indicate malware, "
                "DoS, or misconfiguration."
            )
            alerts.append(("SECURITY", msg))

        if not problems:
            print("  No obvious security issues detected.")



def show_alerts(alerts):
    if not alerts:
        print("\nNo active alerts.")
        return

    print("\nActive Alerts:")
    for idx, (category, message) in enumerate(alerts, start=1):
        print(f"  {idx}. [{category}] {message}")


def acknowledge_alert(alerts):
    if not alerts:
        print("\nNo alerts to acknowledge.")
        return

    show_alerts(alerts)
    choice = input("Enter alert number to acknowledge (or blank to cancel): ").strip()
    if not choice:
        return

    try:
        idx = int(choice)
        if 1 <= idx <= len(alerts):
            removed = alerts.pop(idx - 1)
            print(f"Acknowledged alert: [{removed[0]}] {removed[1]}")
        else:
            print("Invalid alert number.")
    except ValueError:
        print("Please enter a valid alert number.")