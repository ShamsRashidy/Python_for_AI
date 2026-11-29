print("========Std grade calc===========")
name = input("Enter student name: ")

subject1 = float(input("Enter marks for subject 1: "))
subject2 = float(input("Enter marks for subject 2: "))  
subject3 = float(input("Enter marks for subject 3: "))

total = subject1 + subject2 + subject3
average = total / 3
print("\n===== Student Grade Information =====")
print("Student Name: ", name)
print("Total Marks: ", total)
print("Average Marks: ", average)
print("Passed:", average >= 55)

