print("=== Power Calculator ===")

base = int(input("Enter your base number: "))

exponent = int(input("Enter your power number: "))

result = 1

for i in range(1,exponent+1):
    result = result * base
    print("result = ",result)

print("base = ",base)
print("exponent = ",exponent)