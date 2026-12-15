assignments = []
Status = ["Incomplete", "Complete"]

def add_assignment():
    assignment = input("Enter the assignment: ")
    Class = input("Enter the class: ")
    Date = input("Enter the due date (MM/DD/YYYY): ")

    assignments.append((assignment, Class, Date, Status[0]))
    print("Assignment added.")

def view_assignment():
    for x in assignments:
        print(f"Assignment: {x[0]}, Class: {x[1]}, Due Date: {x[2]}, Status: {x[3]}")
        break
    print("These are your Upcoming assignments")


while True:
    Choice = int(input("Enter Choices 1 - 5: "))
    if Choice == 1:
        add_assignment()
    elif Choice == 2:
        view_assignment()
    elif Choice == 3:
        complete_assignment()
    elif Choice == 4:
        remove_assignment()
    elif Choice == 5:
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number from 1 to 5.")