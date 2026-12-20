# PART 1: Star pyramid pattern
print("===== STAR PYRAMID PATTERN =====")

rows = int(input("Enter the number of rows: "))

for i in range(1,rows+1):
    for j in range(i):
        print("*", end=" ")
    print()


# PART 2: Floyd's Triangle pattern
print("===== FLOYD'S TRIANGLE =====")

floyd_rows = int(input("Enter the number of rows for floyd triangle: "))

num = 1
for i in range(1,floyd_rows+1):
    for j in range(i):
        print(num,end=" ")
        num += 1
    print()
    

 
# PART 3: Diamond number pattern
print("===== DIAMOND NUMBER PATTERN =====")

diamond_rows = int(input("Enter the number of rows for diamond pattern: "))
for i in range(1,diamond_rows+1):
    for j in range(diamond_rows-i):
        print(" ",end=" ")
    for k in range(2*i-1):
        print("*",end=" ")   
    print()

for i in range(diamond_rows-1,0,-1):
    for j in range(diamond_rows-i):
        print(" ",end=" ")
    for k in range(2*i-1):
        print("*",end=" ")
    print()
