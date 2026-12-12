title = "Python Lists: A Quick Guide!"
cleaned = ""
for char in title.lower():
    cleaned += char if char.isalnum() else " "
stem = "-".join(cleaned.split()) or "untitled"
print(stem + ".txt")
