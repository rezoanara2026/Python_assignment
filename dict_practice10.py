sales = [
    {"product": "Pen", "quantity": 3, "price": 15},
    {"product": "Book", "quantity": 2, "price": 120},
    {"product": "Pen", "quantity": 5, "price": 15},
    {"product": "Bag", "quantity": 1, "price": 850},
    {"product": "Book", "quantity": -1, "price": 120},
    {"product": "Ruler", "quantity": 4, "price": 20}
]

revenue = {}
total_revenue = 0
high_transactions = []
invalid = 0

for sale in sales:
    product = sale["product"]
    quantity = sale["quantity"]
    price = sale["price"]

    if quantity <= 0 or price < 0:
        invalid += 1
        continue

    amount = quantity * price

    if product not in revenue:
        revenue[product] = 0

    revenue[product] += amount
    total_revenue += amount

    if amount >= 200:
        high_transactions.append(product)

highest_product = max(revenue, key=revenue.get)

print("Revenue by Product:", revenue)
print("Total Revenue:", total_revenue)
print("Highest Revenue Product:", highest_product)
print("High Transactions:", high_transactions)
print("Invalid Records:", invalid)