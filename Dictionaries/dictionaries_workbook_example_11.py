stock = {"pen": 8, "pad": 2}
request = {"pen": 3, "pad": 4, "clip": 1}
for item, needed in request.items():
    available = stock.get(item, 0)
    if available >= needed:
        stock[item] -= needed
        print(f"{item}: issued {needed}, left {stock[item]}")
    else:
        print(f"{item}: need {needed}, available {available}")
