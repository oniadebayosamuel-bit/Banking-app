print("CBT Questions")
score = 0
question1 = input("""Question 1: What is the capital of Nigeria?
                  a. Lagos
                  b. Abuja
                  c. Enugu
Your answer: """)
if question1.lower().strip() == "b":
    print("correct")
    score += 1
else:
    print("Wrong answer")
question2 = input("""Question 2: Who is the President of Nigeria?
                  a. Tinubu
                  b. Obama
                  c. Trump
Your answer: """)
if question2.lower().strip() == "a":
    print("correct")
    score += 1
else:
    print("Wrong answer")
question3 = input("""Question 3: Who is the Governor of Lagos state?
                  a. Aregbesola
                  b. Tinubu
                  c. Sanwo-olu
Your answer: """)
if question3.lower().strip == "c":
    print("correct")
    score += 1
else:
    print("Wrong answer")
print(f"Your total score is:{score} out of 3")