def count_longest_streak(string):
    listOfAllCharacters = list(string) #turn the given string into a list
    highestFrequency = 0 #count the highest number of occurences of a unique value
    length = len(listOfAllCharacters) #total number of elements in the list
    for a in range(0, length - 1): #loop through all elements except the last one as the last one's count is will be 1
        count = 1 #set the counter to be 1 (by the number checked which is listOfCharacters[a] is already checked)
        for b in range(a + 1, length): #loop through all the numbers except listOfCharacters[a] which was already checked
            if (listOfAllCharacters[a] == listOfAllCharacters[b]): #if listOfCharacters[a] is the same as listOfCharacters[b]
                count += 1 #increase the count by one
                if (highestFrequency < count): #if the count is more than the highestFrequency 
                    highestFrequency = count #the count will override the highestFrequency
    return highestFrequency


print(count_longest_streak("1111111283747588"))