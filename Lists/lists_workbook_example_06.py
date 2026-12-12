items = [42, "blue"]
alias = items
alias[0] = 99
copy = items.copy()
print(items, alias is items)
print(copy is items, copy[1] is items[1])
