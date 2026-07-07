import yaml
import re

from netmiko import ConnectHandler


# ==========================================
# Inventory
# ==========================================

with open("inventory.yaml") as f:
    inventory = yaml.safe_load(f)


# ==========================================
# Generic Command Runner
# ==========================================
def get_connection(device):

    dev = inventory["devices"][device].copy()

    dev.pop("access_interface", None)
    dev.pop("locator", None)

    return ConnectHandler(**dev)

def run_command(device, command):

    with get_connection(device) as conn:
        return conn.send_command(command)

def get_l2vpn_xconnect(device):

    output = run_command(
        device,
        "show l2vpn xconnect detail"
    )

    return {
        "router": device,
        "raw_output": output
    }

# ==========================================
# Software Version Functions
# ==========================================

def get_version(device):

    output = run_command(
        device,
        "show version"
    )

    version = "unknown"

    match = re.search(
        r"Version\s+(\S+)",
        output
    )

    if match:
        version = match.group(1)

    return {
        "router": device,
        "version": version
    }


def get_versions_all():

    results = []

    for router in inventory["devices"]:

        try:

            results.append(
                get_version(router)
            )

        except Exception as e:

            results.append(
                {
                    "router": router,
                    "version": "ERROR",
                    "error": str(e)
                }
            )

    return results


def version_report():

    output = []

    output.append("")
    output.append("Network Software Inventory")
    output.append("")

    for item in get_versions_all():

        output.append(
            f"{item['router']:4} {item['version']}"
        )

    return "\n".join(output)


def find_routers_by_version(version):

    matches = []

    for router in get_versions_all():

        if router["version"] == version:

            matches.append(
                router["router"]
            )

    return matches


# ==========================================
# ISIS Functions
# ==========================================

def get_isis_neighbors(device):

    output = run_command(
        device,
        "show isis neighbors"
    )

    neighbors = []

    for line in output.splitlines():

        line = line.strip()

        if not line:
            continue

        if line.startswith("R") or line.startswith("PCE_"):

            fields = line.split()

            neighbors.append(
                {
                    "neighbor": fields[0],
                    "local_interface": fields[1]
                }
            )

    return {
        "router": device,
        "neighbors": neighbors
    }


def get_isis_neighbors_all():

    results = []

    for router in inventory["devices"]:

        try:

            results.append(
                get_isis_neighbors(router)
            )

        except Exception as e:

            results.append(
                {
                    "router": router,
                    "error": str(e)
                }
            )

    return results


# ==========================================
# LLDP Functions
# ==========================================

def get_lldp_neighbors(device):

    output = run_command(
        device,
        "show lldp neighbors"
    )

    neighbors = []

    for line in output.splitlines():

        line = line.strip()

        if not line:
            continue

        if line.startswith("R") or line.startswith("PCE_"):

            fields = line.split()

            neighbors.append(
                {
                    "neighbor": fields[0],
                    "local_interface": fields[1]
                }
            )

    return {
        "router": device,
        "neighbors": neighbors
    }


def get_lldp_neighbors_all():

    results = []

    for router in inventory["devices"]:

        try:

            results.append(
                get_lldp_neighbors(router)
            )

        except Exception as e:

            results.append(
                {
                    "router": router,
                    "error": str(e)
                }
            )

    return results


# ==========================================
# Inventory Helper Functions
# ==========================================

def get_all_devices():

    return list(
        inventory["devices"].keys()
    )


def device_exists(device):

    return (
        device in inventory["devices"]
    )