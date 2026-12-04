products = {
 "laptop": {"price": 1200, "stock": 5},
 "mouse": {"price": 25, "stock": 40},
 "keyboard": {"price": 45, "stock": 20},
 "monitor": {"price": 300, "stock": 7}
}
users = {
 "alice": {"email": "alice@example.com", "premium": True},
 "bob": {"email": "bob@example.com", "premium": False},
 "charlie": {"email": "charlie@example.com", "premium": True}
}
#
# # 1
# print(products.keys())
#
# # 2
#
# print(products["mouse"]["price"])
#
# # 3
#
# products['usb-c hub']={'price':25,'stock':12}
# print(products)

# 4

# products['mouse']['stock'] = 35
# print(products["mouse"])

# 5

# products.pop('keyboard')
# print(products.keys())

# 6

# for product in products:
#     if product == "monitor":
#         print("Si")

# 7

# for key in products.items():
#    print(key)

# 8
# poc_estoc = []
#
# for nom in products:
#     if products[nom]['stock'] < 10:
#         poc_estoc.append(nom)
# print(poc_estoc)


#
# total = 0
# for key in products.values():
#     total += key['price'] * key['stock']
# print(total)


