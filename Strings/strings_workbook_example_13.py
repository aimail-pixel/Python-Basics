line = "INFO: Printer ready"
level, message = line.split(": ", 1)
print(level.casefold(), message)
print(message.startswith("Printer"), message.find("ready"))
