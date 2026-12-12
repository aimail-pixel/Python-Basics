directory = {"office": "010", "lab": "024", "library": "031"}
queries = [" Lab ", "Hall", "Office"]
for query in queries:
    room = query.strip().casefold()
    print(f"{room}: {directory.get(room, 'unknown room')}")
