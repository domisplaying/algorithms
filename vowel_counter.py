word = input("Word: ")
vowels = ["a", "e", "i", "o", "u"]
vowel_count = 0

for i in word:
    if i in vowels:
        vowel_count = vowel_count + 1

print(vowel_count)