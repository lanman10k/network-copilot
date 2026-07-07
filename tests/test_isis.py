from devices import get_isis_neighbors_all

results = get_isis_neighbors_all()

for item in results:

    print("\n====================")
    print(item["router"])
    print("====================")

    print(item["raw_output"])