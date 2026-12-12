stock = {"pen": 0, "pad": 2, "file": 0}
for item, qty in stock.items():
    if qty == 0:
        print(item)
