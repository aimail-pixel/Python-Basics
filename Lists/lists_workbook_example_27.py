personal = ["charger", "bottle", "jacket"]
shared = ["map", "charger", "torch"]
packed = []
for item in personal + shared:
    if item not in packed:
        packed.append(item)
print("Packing list:", ", ".join(packed))
