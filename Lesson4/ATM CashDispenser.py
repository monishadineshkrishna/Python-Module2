print("===== ATM Cash Dispenser=====")
total_100=total_50=total_20=total_10=total_5=total_1=0
customers_served = 0
total_dispense = 0

serving = True

#Outer loop---- one customer
while serving:
    name = input("Enter your name: ")
    amount = int(input(f"Hi {name}! Enter withdrawal amount: "))
    if amount <= 0:
        print("Invalid amount. Please enter a correct amount.")

    remaining = amount #withdrawl amount is initially available
    note_value = 1

    while note_value <= 6:
        if note_value == 1:
            value = 100
        elif note_value == 2:
            value = 50
        elif note_value == 3:
            value = 20
        elif note_value == 4:
            value = 10
        elif note_value == 5:
            value = 5
        else:
            value = 1
        count = remaining // value

        if count > 0 :
            print(f"{count} x {value}-unit note(s) = {count*value}")
            if value == 100:
                total_100 += count
            elif value == 50:
                total_50 += count
            elif value == 20:
                total_20 += count
            elif value == 10:
                total_10 += count
            elif value == 5:
                total_5 += count
            else:
                total_1 += count
        note_value += 1

    customers_served += 1
    total_dispense += amount
    print(f"Transaction completed, {name}!\n")
    next_customer = input("Next customer? (yes/no): ").strip().lower()

    if next_customer != "yes":
        serving = False

print("\n=== Daily Denomination Report ===")
for slot in range(1,7):
    if slot == 1:
        value,total = 100, total_100
    elif slot == 2: value, total = 50, total_50
    elif slot == 3: value, total = 20, total_20
    elif slot == 4: value, total = 10, total_10
    elif slot == 5: value, total = 5, total_5
    else: value, total = 1, total_1

    if total > 0:
        print(f"  {value}-unit notes dispensed : {total} ", end="")
        for note in range(total):             # inner for -- one symbol per note
            print("=", end="")
        print()

print(f"\nCustomers served : {customers_served}")
print(f"Total dispensed  : {total_dispense} units")
print("ATM session closed. Goodbye!")