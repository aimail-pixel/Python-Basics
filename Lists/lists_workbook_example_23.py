red = ["Mira"]
blue = ["Arya", "Mira"]
green = ["Tara"]
print(red + blue + green)

roster = red.copy()
roster.extend(blue)
roster.extend(green)
print(roster)

unique = []
for name in roster:
    if name not in unique:
        unique.append(name)
print(unique)
