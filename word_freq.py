all_in_file = []
all_in_stop_english = []

book_file=r"C:\Users\65945\OneDrive - Temasek Polytechnic\Semester_2\DSAG-Data Structures and Algorithms\Assesments\book_04.txt"
with open(book_file,'r', encoding="utf-8") as f:
    for name in f:
        all_in_file.append(name.rstrip())
        
stop_english_file=r"C:\Users\65945\OneDrive - Temasek Polytechnic\Semester_2\DSAG-Data Structures and Algorithms\Assesments\stop_words_english.txt"
with open(stop_english_file,'r', encoding="utf-8") as f:
    for name in f:
        all_in_stop_english.append(name.rstrip())

#remove \ufeff which is not part of the book
length = len(all_in_file[0])
all_in_file[0] = all_in_file[0][1:length]

#Convert to a string
use_str = ''

for ele in all_in_file:
    use_str = use_str + ele
    
#Convert to lowercase and remove punctuation
hold_str = ""
punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~“‘'''

for s in use_str:
    if s in punctuations:
        continue
    else:
        if s.isalpha():
            hold_str = hold_str + s.lower()
        else:
            hold_str = hold_str + s

#Remove extra spacing
book4 = []

book4_word_list = list(hold_str.split(" "))

while("" in book4_word_list):
    book4_word_list.remove("")

for s in book4_word_list:
    if s in all_in_stop_english:
        continue
    else:
        book4.append(s)
        
#Put it in a dictionary and count
new_dictionary = {}
keys = []
values = []

unique_words = set(book4)
for words in unique_words:
    new_dictionary[words] = book4.count(words)
    
sort_dictionary = sorted(new_dictionary.items(), key=lambda x:x[1], reverse=True)
for i in sort_dictionary:
    keys.append(i[0])
    values.append(i[1])
    
for i in range(10):
    print(f"{keys[i]} {values[i]}")