from ollama import chat
import json


VALID_INTENTS = [
    "show_version",
    "show_interfaces",
    "show_bgp_summary",
    "show_isis_neighbors",
    "find_path",
    "network_summary",
    "create_evpn_vpws",
    "unknown"
]


SYSTEM_PROMPT = """
You are a network intent extraction engine.

Your ONLY job is to convert the user's request into JSON.

Rules:

- Return ONLY valid JSON.
- Never explain anything.
- Never add markdown.
- Never add notes.
- Never invent router names.
- Never invent VLAN numbers.
- Never invent missing values.
- If the request applies to the whole network use "all".
- If you cannot determine the intent return:
  {"intent":"unknown"}

Supported intents

show_version
show_interfaces
show_bgp_summary
show_isis_neighbors
find_path
network_summary
create_evpn_vpws
unknown

Examples

User:
show version on R1

Output:
{"intent":"show_version","device":"R1"}

User:
show all versions

Output:
{"intent":"show_version","device":"all"}

User:
show isis neighbors

Output:
{"intent":"show_isis_neighbors","device":"all"}

User:
how is the network

Output:
{"intent":"network_summary"}

User:
show path from R1 to R9

Output:
{"intent":"find_path","source":"R1","destination":"R9"}

User:
create evpn vpws between R1 and R3 vlan 200

Output:
{"intent":"create_evpn_vpws","endpoint_a":"R1","endpoint_b":"R3","vlan":200}

User:
build l2 service from R1 to R3 vlan 300

Output:
{"intent":"create_evpn_vpws","endpoint_a":"R1","endpoint_b":"R3","vlan":300}

User:
build eline service between R1 and R3 vlan 500

Output:
{"intent":"create_evpn_vpws","endpoint_a":"R1","endpoint_b":"R3","vlan":500}
"""


def parse_intent(user_input):

    response = chat(
        model="llama3.1:8b",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": user_input
            }
        ],
        options={
            "temperature": 0,
            "num_predict": 100
        }
    )

    raw_response = response["message"]["content"].strip()

    print(f"\nLLM Response: {raw_response}")

    try:

        intent = json.loads(raw_response)

    except Exception as e:

        raise ValueError(
            f"Invalid JSON returned by model:\n{raw_response}"
        ) from e

    if "intent" not in intent:

        raise ValueError("Intent missing")

    if intent["intent"] not in VALID_INTENTS:

        intent["intent"] = "unknown"

    #
    # Validate by intent type
    #

    match intent["intent"]:

        case "show_version" | "show_interfaces" | \
             "show_bgp_summary" | "show_isis_neighbors":

            intent.setdefault("device", "all")

        case "network_summary":

            pass

        case "find_path":

            if "source" not in intent or \
               "destination" not in intent:

                raise ValueError(
                    "find_path requires source and destination"
                )

        case "create_evpn_vpws":

            required = [
                "endpoint_a",
                "endpoint_b",
                "vlan"
            ]

            for field in required:

                if field not in intent:

                    raise ValueError(
                        f"{field} missing"
                    )

        case "unknown":

            pass

    return intent
