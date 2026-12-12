readings = [28, 35, 31, 42, 29, 38]
limit = 30
alerts = [temp for temp in readings if temp > limit]
peaks = sorted(alerts, reverse=True)[:3]
print("Alerts:", len(alerts))
print("Highest readings:", peaks)
