def show_progress():
    if assignments == []:
        print("No assignments Available.")
        return #If the Assignments are Empty then the function will not run at all (Done by Cornell Blackwell.)
    
    total = len(assignments) #Counts the total assignments, so far the count is 0 until 1. is ran
    completed = 0
    for x in assignments: #For every assignment, if the user has a added assignment then it shows it is complete and will add it to the tally
        if x[3] == "Completed":
            completed += 1

    percent = completed / total * 100 #Total Percent is your completed divided by the count of assignments done * 100 for decimal value

    #Bar Settings to Visualize Progress
    BarLength = 20
    BarChar = "~"
    BarChar2 = "."

    fill = int(BarLength * completed / total)#Numerical Percentage
    Bar = BarChar * fill + BarChar2 * (BarLength - fill) #To combine the Bar {Progress}
    print(f"\nProgress: [{Bar}] {percent:.0f}%") #Adds the progress Bar and the percent in its base form.
    print(f"{completed} of {total} assignments completed")
    # This prints the completed number of all assignments