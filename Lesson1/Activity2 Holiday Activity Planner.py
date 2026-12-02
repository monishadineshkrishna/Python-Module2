print("=======================")
print("Holiday Activity Planner ")
print("=======================")

print("Pick your Holiday type\n")
print("1) Beach Holiday   ")
print("2) Mountain Holiday")

holiday_choice = int(input("Enter your holiday choice: "))

if holiday_choice==1:
    print("\nWonderful Choice!")

    print("Pick your beach holiday activity/n")
    print("1) Sand castle building")
    print("2) Swimming in the beach  \n")

    beach_choice = int(input("Enter your choice: "))
    if beach_choice==1:
        print("Great You chose sand castle building.")
        print("Assemble at the shore.")

        print() 
        print("====================================")
        
        print("   Enjoy the journey!               ")
        print("====================================")
    elif beach_choice==2:
        print("Great You chose swimming in the beach.")
        print("Get ready with your swim suit!!")

        print() 
        print("====================================")
       
        print("   Enjoy the journey!               ")
        print("====================================")
        
    else:
        print("Invalid choice.")
        print("Please choose a right choice")
elif holiday_choice==2:
    print("Wonderful Choice!")


    print("Pick your mountain holiday activity/n")
    print("1) Hiking to the summit")
    print("2) Watching sun rise   ")

    mountain_choice = int(input("Enter your choice: "))
    if mountain_choice==1:
        print("Great you chose hiking. ")
        print("Get ready with your essentials and walking stick.")

        print() 
        print("====================================")
        
        print("   Enjoy the journey!               ")
        print("====================================")

    elif mountain_choice==2:
        print("Great you chose watching sunrise.")
        print("Let's have coffee with sunrise.")

        print() 
        print("====================================")
       
        print("   Enjoy the journey!               ")
        print("====================================")

    else:
        print("Invalid choice.")
        print("Please choose a right choice")
else:
    print("Invalid choice.")
    print("Please choose a right choice")

    
