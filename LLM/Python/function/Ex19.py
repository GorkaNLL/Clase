sales = [
 {"product": "Keyboard", "quantity": 2, "price": 30},
 {"product": "Mouse", "quantity": 3, "price": 15},
 {"product": "Keyboard", "quantity": 1, "price": 35},
 {"product": "Mouse", "quantity": 2, "price": 15}
]



def analyze_sales(sales):
    result = {}

    for sale in sales:
        product = sale['product']
        quantity = sale['quantity']
        price = sale['price']

        if product not in result:
            result[product] = {
                'units': 0,
                'revenue': 0
            }

        result[product]['units'] += quantity
        result[product]['revenue'] += quantity * price

    return result

print(analyze_sales(sales))
