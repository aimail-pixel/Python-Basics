stock = {"pen": 6, "pad": 3, "file": 1}
low = {name: qty for name, qty in stock.items() if qty < 4}
print(low)
