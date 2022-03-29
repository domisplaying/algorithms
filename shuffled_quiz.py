import random
congrat_phrases = ["Good Job!", "Awesome", "Correct!"]
all_in_file = []
questions = []
option_tags = ["", "a. ", "b. ", "c. ", "d. "]
counter = 0
randomise_questions = []
score = 0.00

#get the text inside the quiz.csv file
file = r"C:\Users\65945\OneDrive - Temasek Polytechnic\Semester_2\DSAG-Data Structures and Algorithms\Assesments\quiz.csv"
with open(file,'r') as f:
    for name in f:
        all_in_file.append(name.rstrip())

#randomise the questions and put it in a list called "randomised_questions"
questions.append(all_in_file[0:5])
questions.append(all_in_file[5:10])
questions.append(all_in_file[10:15])
questions.append(all_in_file[15:20])
questions.append(all_in_file[20:25])
questions.append(all_in_file[25:30])
randomised_questions = random.sample(questions, 6)

#randomise the options
for i in range(0,6):  
    temp_remove = randomised_questions[i].pop(0)
    random.shuffle(randomised_questions[i])
    randomised_questions[i].insert(0, temp_remove)

#user interface
for i in range(0,6):
    print(f"Question {i + 1}")
    for j in randomised_questions[i]:
        print(f"{option_tags[counter]}{j}")
        counter = counter + 1
    counter = 0
    response = input("")
    if response == "a":
        print(f"{random.choice(congrat_phrases)}")
        score = score + 1
    else:
        print("Sorry, you selected a wrong option, the correct answer is option a")
    print("")

score_percentage = (score/6) * 100
print("End of the quiz, your score is {:.2f}".format(score_percentage))



#Please hardcode it. So that it can take in multiple questions and add more comments