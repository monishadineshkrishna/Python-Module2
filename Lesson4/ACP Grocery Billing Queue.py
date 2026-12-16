print("==== Grocery Billing Queue ====")

low_price=medium_price=high_price=0
customers_served = 0
total_sales = 0

billing = True

while billing:
    name = input("Enter your name: ")
    no_of_items = int(input("How many items you bought?: "))

    if no_of_items <= 0:
        print("Please buy some items and do billing.")
        continue
       
    customer_total = 0
    item_number = 1
    while item_number <= no_of_items:
        item_name = input("Enter item name: ")
        item_price = int(input("Enter the price of the item: "))
        quantity = int(input("Enter the quantity of the item: "))

        if item_price | quantity <= 0:
            print("Enter a valid amount or quantity please!")
            continue

        item_total = quantity * item_price
        customer_total += item_total

        print(f"{item_name}: {quantity} x {item_price} = {item_total}")

        if item_price < 50:
            low_price += quantity
        elif item_price >50 and item_price <= 100:
            medium_price += quantity
        else:
            high_price += quantity
        item_number += 1
    customers_served += 1
    

    print(f"\ntotal bill for {name}: {customer_total}")
    print("Billing completed!\n")

    again = input("Next customer? (yes/no): ")

    if again != "yes":
        billing = False

print ("\n=== Grocery Category Report ===")
for slot in range(1,4):
    if slot == 1:
        label = "Low price items"
        total = low_price
    elif slot == 2:
        label = "Medium price items"
        total = medium_price
    else:
        label = "High price items"
        total = high_price

    if total > 0:
        print(f"{label}: {total} ",end="")
    for item in range(total):
        print("*",end="")
    print()
