jobs = ["print"]
jobs.append("save")
jobs.extend(["mail", "sync"])
jobs.insert(0, "scan")
print(jobs)
