from devices import (
    get_version,
    get_versions_all,
    get_isis_neighbors,
    get_isis_neighbors_all,
    version_report
)

from services import EVPNVPWS


def execute(intent):

    match intent["intent"]:

        case "show_version":

            if intent["device"] == "all":
                return get_versions_all()

            return get_version(intent["device"])

        case "show_isis_neighbors":

            if intent["device"] == "all":
                return get_isis_neighbors_all()

            return get_isis_neighbors(intent["device"])

        case "network_summary":

            return version_report()

        case "create_evpn_vpws":

            service = EVPNVPWS(
                endpoint_a=intent["endpoint_a"],
                endpoint_b=intent["endpoint_b"],
                vlan=intent["vlan"]
            )

            return (
                service.summary()
                + "\n\nGenerated Configuration\n"
                + "=======================\n"
                + service.render()
            )

        case "unknown":

            return "I don't understand that request yet."

        case _:

            return f"Unsupported intent: {intent['intent']}"
        