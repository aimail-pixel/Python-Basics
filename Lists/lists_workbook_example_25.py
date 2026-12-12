queue = ["notes.pdf", "map.pdf"]
queue.append("quiz.pdf")
queue.insert(0, "urgent.pdf")
completed = queue.pop(0)
print("Printed:", completed)
for place, job in enumerate(queue, start=1):
    print(f"{place}. {job}")
