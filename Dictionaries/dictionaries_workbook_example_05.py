stock = {"pen": 8}
quantity = stock["pen"]
print(quantity is stock["pen"])
stock["pen"] = 6
print(quantity, stock["pen"])
