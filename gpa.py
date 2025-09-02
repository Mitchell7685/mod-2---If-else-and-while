# Mitchell Kehler
# gpa.py 
#/Users/mitchellkehler/Documents/python/If else and while 
# Accept student last name and check for break statement

while True:
    last_name = input("Enter student's last name (or ZZZ to quit): ")
    
    if last_name == "ZZZ":
        print("\nExiting Program")
        break
    
    first_name = input("Enter student's first name: ")
    gpa = float(input("Enter student's GPA: "))
    
    #  Check student GPA to be added to correct honors list
    if gpa >= 3.5:
        print(f"{first_name} {last_name} has been added to the Dean's List.")
    elif gpa >= 3.25:
        print(f"{first_name} {last_name} has been added to the Honor Roll.")
    else:
        print(f"{first_name} {last_name} did not qualify for honors.")
