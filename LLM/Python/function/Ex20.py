orders = [
 {
 "customer": "Anna",
 "items": [
 {"product": "Keyboard", "quantity": 1, "price": 30},
 {"product": "Mouse", "quantity": 2, "price": 15}
 ]
 },
 {
 "customer": "Marc",
 "items": [
 {"product": "Monitor", "quantity": 1, "price": 180}
 ]
 },
 {
 "customer": "Anna",
 "items": [
 {"product": "Mouse", "quantity": 1, "price": 15},
 {"product": "USB cable", "quantity": 3, "price": 8}
 ]
 }
]


def analyze_orders(orders):
    objeto = {}

    for order in orders:
        customer = order["customer"]

        if customer not in objeto:
            objeto[customer] = {
                "orders": 0,
                "total_spent": 0,
                "products": {}
            }

        objeto[customer]["orders"] += 1

        for item in order["items"]:
            producto = item["product"]
            precio = item["price"]
            cantidad = item["quantity"]

            objeto[customer]["total_spent"] += precio * cantidad

            if producto not in objeto[customer]["products"]:
                objeto[customer]["products"][producto] = 0

            objeto[customer]["products"][producto] += cantidad

    return objeto


print(analyze_orders(orders))
