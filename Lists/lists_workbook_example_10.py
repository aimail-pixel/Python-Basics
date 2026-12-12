clubs = ["Chess"]
old_mark = 8
new_mark = 9
record = [clubs, old_mark]

record[0].append("Quiz")
print(clubs)
print(record[0] is clubs)

record[1] = new_mark
print(old_mark, record[1])
print(record[1] is new_mark)
