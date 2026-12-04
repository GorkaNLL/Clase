# Dades inicials:

users = ["alice", "bob", "charlie", "diana"]
products = ["laptop", "mouse", "keyboard", "monitor"]
prices = [1200, 25, 45, 300]  # parallel to products
stock = [5, 40, 20, 7]  # parallel to products
orders = [
    ["alice", "laptop"],
    ["bob", "mouse"],
    ["charlie", "keyboard"],
    ["alice", "mouse"],
]

for idx, product in enumerate(products):
    if product == "keyboard":
        products.pop(idx)
        prices.pop(idx)
        stock.pop(idx)

print(products)
print(prices)
print(stock)
