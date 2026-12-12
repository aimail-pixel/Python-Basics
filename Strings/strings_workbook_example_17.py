raw = "  red / BLUE / Green "
parts = [part.strip().lower() for part in raw.split("/")]
print(", ".join(parts))
