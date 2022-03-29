import random

#Declare the variables
letters = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "l", "m", "n", "o", "p", "q", "r", "s",
"t", "u", "v", "w", "x", "y", "z"]
numbers = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
special_characters = ["!", "@", "#", "$", "%", "&"]
password = ''

#Get the length of the password from the user
length = int(input("Enter the length of the password: "))

use_this = letters + numbers + special_characters

password_as_list = random.sample(use_this, length)

for i in password_as_list:
    password = password + i

print(f"Your new password is : {password}")