print("Welcome to the quiz game")

playing = input("Do you want to play?(yes/no) ") #check whether the player wants to play

if playing != ("yes" or "Yes") : #stops the program if do not want to play
    quit()

print("Okay! Let's Play:)")

score = 0

answer = input("What is the capital of Germany? ") #question 1
if answer.lower() == ("berlin") : 
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("What is the chemical symbol for gold? ") #quetion 2
if answer.lower() == ("au") : 
    print("Correct!")
    score += 1
    
else:
    print("Incorrect!")

answer = input("How many bones are there in an adult human body? ") #question 3
if int(answer) == 206 : 
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("What is the name of the first computer virus? ") #question 4
if answer.lower() == ("creeper") : 
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("Which country has the most natural lakes? ") #question 5
if answer.lower() == ("canada") : 
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("Which planet has the most moons? ") #question 6
if answer.lower() == ("saturn") : 
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("What is the name of the AI assistant by Apple? ") #question 7
if answer.lower() == ("siri") : 
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("Which Disney princess has a pet tiger named Rajah? ") #quesiton 8
if answer.lower() == ("jasmine") : 
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("Which superhero is known as \"The Dark Knight\"? ") #question 9
if answer.lower() == ("batman") : 
    print("Correct!")
    score += 1
else:
    print("Incorrect!")

answer = input("What year was the World Wide Web introduced to the public? ") #question 10
if int(answer) == 1991 : 
    print("Correct!")
    score += 1
else:
    print("Incorrect!")  


print("You got "+ str(score) + " question correct!")  

print("You got "+ str((score/10)*100) + "%.") 
