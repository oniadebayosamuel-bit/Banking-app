# Grade_A = 70-100
# Grade_B = 60-69
# Grade_C = 50-59
# Grade_D = 40-49
# Grade_E = 30-39
# Grade_F = 0-29
print("Grading system")
your_score = int(input("Your score: "))
if 70 <= your_score <= 100:
    print("Your grade is A")
elif 60 <= your_score <= 69:
    print("Your grade is B")
elif 50 <= your_score <= 59:
    print("Your grade is C")
elif 40 <= your_score <= 49:
    print("Your grade is D")
elif 30 <= your_score <= 39:
    print("Your grade is E")
elif 0 <= your_score <= 29:
    print("Your grade is F")
else:
    print("Invalid score")