inventory = {
 "Keyboard": 4,
 "Mouse": 5,
 "Monitor": 2
}
orders = [
 {
 "id": 101,
 "customer": "Anna",
 "items": [
 {"product": "Keyboard", "quantity": 2},
 {"product": "Mouse", "quantity": 2}
 ]
 },
 {
 "id": 102,
 "customer": "Marc",
 "items": [
 {"product": "Keyboard", "quantity": 3},
 {"product": "Monitor", "quantity": 1}
 ]
 },
 {
 "id": 103,
 "customer": "Laura",
 "items": [
 {"product": "Mouse", "quantity": 3},
 {"product": "Monitor", "quantity": 2}
 ]
 },
 {
 "id": 104,
 "customer": "Pau",
 "items": [
 {"product": "Cable", "quantity": 1}
 ]
 }
]



def process_orders(inventory, orders):
    for key, values in inventory.items():
        print(key)
        print(values)




process_orders(inventory, orders)