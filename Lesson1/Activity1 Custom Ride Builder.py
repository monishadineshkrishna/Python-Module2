print("=======================")
print("Welcome to Ride Builder ")
print("=======================")

print("Pick Your Vechicle/n")
print ("1) Bike")
print("2) Car  ")
print()

choice = int(input("Enter your choice: "))
print()

if choice==1:
    print("Step 2: Pick your Bike type")
    print("1) Scooty")
    print("2) Mountain bike")

    bike_choice = int(input("Enter your bike choice: "))

    if bike_choice == 1:
         print("You picked  : Scooty")
         print("Top speed   : 80 km/h")
         print("Best for    : City roads")
    else:
         print("You picked  : Mountain Bike")
         print("Top speed   : 40 km/h")
         print("Best for    : Off-road trails")
elif choice==2:
     print("Step2: Pick your Car type")
     print("1) Sedan")
     print("2) SUV  ")

     car_choice = int(input("Enter your car choice: "))

     if car_choice==1:
          print("You picked  : Sedan")
          print("Seats       : 5 passengers")
          print("Best for    : Family trips")
     else:
          print("You picked  : SUV")
          print("Seats       : 7 passengers")
          print("Best for    : Off-road adventures")
 
else:
      print("That was not a valid choice.")
      print("Please enter 1 for Bike or 2 for Car.")

print() 
print("====================================")
print("   Your custom ride is ready!       ")
print("   Enjoy the journey!               ")
print("====================================")


