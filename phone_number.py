def num_name():
    phone_number = input("Enter an 8 digit phone number: ")
    if "0" in phone_number: #Error if 0 is inside
        print("Invalid phone number for words")
    elif "1" in phone_number: #Error if 1 is inside
        print("Invalid phone number for words")
    else:
        number_letters = [["0"], ["1"], ["A", "B", "C"], ["D", "E", "F"], ["G", "H", "I"], ["J", "K", "L"], ["M", "N", "O"], 
        ["P", "Q", "R", "S"], ["T", "U", "V"], ["W", "X", "Y", "Z"]] #All the values
        all_possible_values = [] #This list stores all the possible values
        create_possibe_values(phone_number,number_letters,all_possible_values)
        for values in all_possible_values: #Prints out all the values in the list
            print(values)

def create_possibe_values(phone_number, number_letters, all_possible_values, possible_value = "", index_inside_nested_list = 0):
    #possible_values is an empty string and during the loops, values will be placed inside it 
    #index_inside_nested_list is the index of the list inside the list inside number_letters
    if index_inside_nested_list == len(phone_number): 
        all_possible_values.append(possible_value)
        return
        #When index_inside_nested_list is equals to the length of the given phone_number, the possible_values string would enough values
        #Then add the possible_values string to the all_possible_values list
    for i in number_letters[int(phone_number[index_inside_nested_list])]:
        create_possibe_values(phone_number, number_letters, all_possible_values, possible_value = possible_value + i, 
        index_inside_nested_list = index_inside_nested_list + 1)
        #Number is 23456789
        #Loop 1: i = number_letters[int(phone_number[index_inside_nested_list])] which is numbers_letters[2][0] which is A
        #Add A to possible_value "A" | Increase the index_inside_nested_list by 1; 1
        #possible_value in loop 2 will be "AD"
num_name()