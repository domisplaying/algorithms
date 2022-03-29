def add_big(first_num, second_num):
    first_num_reverse = first_num[::-1] #Reverse both list given
    second_num_reverse = second_num[::-1]
    answer = [] #The answer will be in this list

    if len(first_num_reverse) < len(second_num_reverse): #If the second list is bigger than the first list
        diff_length = len(second_num_reverse) - len(first_num_reverse) #Find the length difference as the lists are being reversed and need to be of the same length
        i = 0
        while i < diff_length: #Making both list have an equal number of digits
            first_num_reverse.append(0) 
            i = i + 1
            
    elif len(second_num_reverse) < len(first_num_reverse): #If the first list is bigger than the second list; same concept as lines 6 to 11
        diff_length = len(first_num_reverse) - len(second_num_reverse)
        i = 0
        while i < diff_length:
            second_num_reverse.append(0)
            i = i + 1

    not_carrying_1 = True #This variable is to check whether there is 1 carried to the next number
    for index in range(0, len(first_num_reverse)): #Loop all the variables
        added = first_num_reverse[index] + second_num_reverse[index] #Adding the numbers into this variable that will go to the final answer
        if not_carrying_1 == False: #If there 1 carried to these numbers
            added = added + 1 #Add 1
            if added > 9: #If the number that is going to be added is more than 9 (10 or more)
                added = added - 10 #Remove 10
                not_carrying_1 = False #Carry 1 to the next number
            else:
                not_carrying_1 = True #Nothing is being carried 
        else: #There is no carrying 1 to these numbers
            if added > 9: #If the number that is going to be added is more than 9 (10 or more)
                added = added - 10 #Remove 10
                not_carrying_1 = False #Carry 1 to the next number
        answer.append(added) #After all the conditions append to the answer and repeat the loop
    if not_carrying_1 == False: #After the loop, if there is still 1 being carried
        answer.append(1) #Append 1 to the as there is 1 being carried over

    answer = answer[::-1] #Reverse the answer as both list were reversed earlier in lines 2 and 3
    print(answer) #Show the answer

        
add_big([8, 2, 4, 5, 5, 5], [4, 5, 6, 5, 5, 5]) #Call the functions and put in the lists