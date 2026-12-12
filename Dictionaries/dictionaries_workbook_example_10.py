votes = ["Blue", "Green", " blue ", "Red", "Green", "Blue"]
counts = {}
for vote in votes:
    choice = vote.strip().title()
    counts[choice] = counts.get(choice, 0) + 1
for choice, total in counts.items():
    print(f"{choice}: {total}")
