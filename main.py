import sys
import getpass

import Read_Device as rd
import operation as op
import write as wr


DEVICE_FILE = "devices.txt"

USERS = {
    "viewer": {"password": "viewer123", "role": "viewer"},
    "operator": {"password": "operator123", "role": "operator"},
    "netadmin": {"password": "network123", "role": "network"},
    "secanalyst": {"password": "security", "role": "security"},
}


def login():
    """Authenticate the user and return (username, role)."""
    print("╔══════════════════════════════════════════════╗")
    print("║      COMPREHENSIVE NETWORK PLATFORM          ║")
    print("╚══════════════════════════════════════════════╝")

    for _ in range(3):
        username = input("Username: ").strip()
        password = getpass.getpass("Password: ")

        user = USERS.get(username)
        if user and user["password"] == password:
            print(f"\nWelcome, {username} (role: {user['role']})\n")
            return username, user["role"]

        print("Invalid username or password, try again.\n")

    print("Too many failed attempts. Exiting.")
    sys.exit(1)


def can_modify_devices(role):
    return role == "network_admin"


def can_run_security(role):
    return role in ("security_analyst", "network_admin", "operator")


def can_ack_alerts(role):
    return role in ("operator", "network_admin", "security_analyst")


def main():
    username, role = login()

    try:
        devices = rd.read_devices(DEVICE_FILE)
    except FileNotFoundError:
        print(f"Device file '{DEVICE_FILE}' not found. Exiting.")
        sys.exit(1)

    alerts = []

    while True:
        print(
            f"""
        ╔══════════════════════════════════════════════╗
        ║        NETWORK MANAGEMENT SYSTEM             ║
        ║  Logged in as: {username:<30}║
        ║  Role: {role:<38}║
        ║══════════════════════════════════════════════║
        ║ 1. Show Devices                              ║
        ║ 2. Monitor Device Health                     ║
        ║ 3. Traffic Analysis (NetFlow style)          ║
        ║ 4. Security Check                            ║
        ║ 5. Auto‑Discover Devices (A‑grade)           ║
        ║ 6. Backup Configuration (A‑grade)            ║
        ║ 7. Alerts Dashboard                          ║
        ║ 8. Add / Update Device (Network Admin only)  ║
        ║ 9. Exit                                      ║
        ╚══════════════════════════════════════════════╝
        """
        )

        choice = input("Enter your choice (1‑9): ").strip()

        if choice == "1":
            op.show_devices(devices)

        elif choice == "2":
            if role == "viewer":
                print("Viewers cannot modify device state.")
            else:
                op.monitor_device(devices, alerts)
                wr.update_devices(DEVICE_FILE, devices)

        elif choice == "3":
            op.traffic_analysis(devices, alerts)

        elif choice == "4":
            if not can_run_security(role):
                print("Your role is not allowed to run security checks.")
            else:
                op.security_check(devices, alerts)

        elif choice == "5":
            if not can_modify_devices(role):
                print("Only Network Admin can run auto‑discovery.")
            else:
                op.auto_discover_devices(devices)
                wr.update_devices(DEVICE_FILE, devices)

        elif choice == "6":
            if not can_modify_devices(role):
                print("Only Network Admin can back up configuration.")
            else:
                op.backup_config(devices)

        elif choice == "7":
            op.show_alerts(alerts)
            if can_ack_alerts(role):
                op.acknowledge_alert(alerts)
            else:
                print("Your role is read‑only for alerts.")

        elif choice == "8":
            if not can_modify_devices(role):
                print("Only Network Admin can add or modify devices.")
            else:
                op.add_or_update_device(devices)
                wr.update_devices(DEVICE_FILE, devices)

        elif choice == "9":
            print("Thank you for using Network Management System.")
            break

        else:
            print("Please enter a valid option (1‑9).")


if __name__ == "__main__":
    main()op