
products = {
    "rice": 75,
    "milk": 90,
    "bread": 55,
    "egg": 15,
    "apple": 180,
    "oil": 190,
    "sugar": 130,
    "salt": 45,
    "soap": 60,
    "tea": 220
}

ordered = {}

print("Available Products:")
for name, price in products.items():
    print(name, ":", price)


while True:
    product_name = input("\nEnter product name (or done): ").lower()

    if product_name == "done":
        break

    if product_name not in products:
        print("Product not available")
        continue

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Invalid quantity. Enter a positive quantity.")
        continue

    if product_name in ordered:
        ordered[product_name] += quantity
    else:
        ordered[product_name] = quantity

print("\n----- Grocery Bill -----")

grand_total = 0

for name, quantity in ordered.items():
    unit_price = products[name]
    item_total = unit_price * quantity

    print("Product:", name)
    print("Unit price:", unit_price)
    print("Quantity:", quantity)
    print("Item total:", item_total)
    print("--------------------")

    grand_total += item_total

print("Grand Total:", grand_total)

    