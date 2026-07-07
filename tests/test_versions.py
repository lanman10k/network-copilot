# test_versions.py

from devices import get_versions_all

results = get_versions_all()

print("\nNetwork Software Inventory\n")

for item in results:
    print(
        f"{item['router']:5} {item['version']}"
    )
    