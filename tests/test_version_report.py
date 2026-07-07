# test_version_report.py

from devices import get_versions_all

versions = get_versions_all()

print("\nVersion Summary\n")

version_map = {}

for item in versions:

    version = item["version"]

    if version not in version_map:
        version_map[version] = []

    version_map[version].append(item["router"])

for version, routers in version_map.items():

    print(f"{version}")

    for router in routers:
        print(f"   {router}")

    print()
    