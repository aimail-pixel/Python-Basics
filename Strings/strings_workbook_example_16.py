log = """INFO: Service started
ERROR: Timeout at 09:15
WARN: Retrying
ERROR: Printer offline"""
for line in log.splitlines():
    level, separator, message = line.partition(":")
    if separator and level.strip().upper() == "ERROR":
        print(message.strip())
