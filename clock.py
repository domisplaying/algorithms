import time

time_entered = input("Please enter time hr:min:sec ")
list_split = time_entered.split(":") #Split all the variables into list elements and remove the semicolon
clock = [int(i) for i in list_split] #Turns the variables in the list into integers
if clock[0] < 24 and clock[0] >= 0: #Checking if the hours, minutes and seconds is within range
    if clock[1] < 60 and clock[1] >= 0: 
        if clock[2] < 60 and clock[2] >= 0: 
            while True: #Set an infinite loop so that the timer moves 
                time.sleep(1) #Program takes one second to run so that it can match a clock
                hours = str(clock[0]) #Convert the list variables into string as the method for .zfill requires a string and not integer
                minutes = str(clock[1])
                seconds = str(clock[2])
                clock_shown = hours.zfill(2) + ":" + minutes.zfill(2) + ":" + seconds.zfill(2) #Combining the variables to form a clock
                print(clock_shown, end="\r") #end with "\r" to overwrite the printed line
                clock[2] = clock[2] + 1 #Increase the seconds by one
                if clock[2] == 60: #If the seconds reach 60 proceed to the next line if not restart to line 10
                    clock[2] = clock[2] - 60 #Reset the seconds back to 0 
                    clock[1] = clock[1] + 1 #Increase the minutes by 1
                    if clock[1] == 60: #If the minutes reach 60 proceed to the next line if not restart to line 10
                        clock[0] = clock[0] + 1 #Increase the hours by 1
                        clock[1] = clock[1] - 60 #Reset the minutes back to 0
                        if clock[0] == 24: #If the hours reach 24 proceed to the next line if not restart to line 10
                            clock[0] = clock[0] - 24 #Reset the hours to 0
                            clock[1] == clock[1] - 60 #Reset the minutes to 0
                            clock[2] == clock[2] - 60 #Reset the seconds to 0
        else:
            print("Enter a valid time")
    else:
        print("Enter a valid time")
else:
    print("Enter a valid time")