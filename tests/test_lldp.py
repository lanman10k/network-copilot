from devices import get_lldp_neighbors_all

results = get_lldp_neighbors_all()

for item in results:

    print("\n====================")
    print(item["router"])
    print("====================")

    print(item["raw_output"])