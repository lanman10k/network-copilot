Network Copilot

Purpose:
Natural language interface for IOS-XR lab automation.

Architecture:

main.py
  |
intent.py
  |
dispatcher.py
  |
devices.py
  |
IOS-XR Routers

topology.py
  |
NetworkX graph
  |
Path calculations

Current Features:
- show version R1
- show versions all
- find routers by version
- ISIS topology discovery
- path calculation

Planned:
- LLDP validation
- SR-PCE path lookup
- SRv6 path tracing
- topology visualization
