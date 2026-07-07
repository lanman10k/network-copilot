# test_isis_all.py

from devices import get_isis_neighbors_all

for item in get_isis_neighbors_all():
    print(item)
    