jobs = ["scan", "save", "save", "sync"]
jobs.remove("save")
print("Completed:", jobs.pop(0))
del jobs[1:]
print("Remaining:", jobs)
