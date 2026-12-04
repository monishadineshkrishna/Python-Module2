total_hw = 4

completed_hw = 0
hw_num = 1

while completed_hw < total_hw:

    if hw_num == 1:
        next_hw = "English Homework"
    elif hw_num == 2:
        next_hw = "Math Homework"
    elif hw_num == 3:
        next_hw = "Hindi Homework"
    else:
        next_hw = "UOI Homework"

    answer = input(f"Have you finished {next_hw}: (yes/no): ")

    if answer == "yes":
        completed_hw +=1
        hw_num +=1
        print("Great job!")
    elif answer == "no":
        print("Go back and complete the homework.")
        incomplete_hw = 1
        completed_hw +=1
        hw_num +=1

if incomplete_hw == 0:
    completed_hw = completed_hw
else:
    completed_hw = completed_hw-incomplete_hw

print("Total homework to complete is = ",total_hw - completed_hw)
