#Quiz Game
import time
Questions = ("How many elements are in the periodic table?: ",
                "Which animal lays the largest eggs?: ",
                "What is the most abundant gas in Earth's atmosphere?: ",
                "How many bones are in the human body?: ",
                "Which planet in the solar system is the hottest?: ") 

Options = (("A. 116", "B. 117", "C. 118", "D. 119"),
              ("A. Whale", "B. Crocodile", "C. Elephant", "D. Ostrich"),
              ("A. Nitrogen", "B. Oxygen", "C. Argon", "D. Carbon-Dioxide"),
              ("A. 206", "B. 207", "C. 208", "D. 209"),
              ("A. Mercury", "B. Venus", "C. Earth", "D. Mars")) 

Answers = ("C", "D", "A", "A", "B") 
Guesses = [] 
Score =0 
k = 0 
Guess ="" 
Question_Num = 0 

for i in range(0,5):
  Question_Num = i + 1 
  print(f"{Question_Num}. {Questions[i]}") 

  for x in Options[i]:
    print(x) 

  while k != 3 and Guess != Answers[i]:
    Guess = (input("Please input your answer (A, B, C, or D): ")).upper() 
    if Guess == Answers[i]:
     print("Correct!") 
    else:
     print("Incorrect!") 
     k += 1 
  
  if Guess == Answers[i]:
    Score += 1 
  
  Guesses.append(Guess) 
  k = 0 
  Guess = "" 
  print() 

print("Answers: ", end="") 
for x in Answers:
  print(x, end=" ") 
print() 

print("Guesses: ", end="") 
for x in Guesses:
  print(x, end=" ") 
print() 

def countdown(end, start = 1):
  for i in reversed(range(start, end + 1)):
    print(i) 
    time.sleep(1) 
countdown(5) 

if Score > 3:
  print(f"You got {Score} correct, well done!") 
else:
  print(f"You got {Score} questions correct, better luck next time")   