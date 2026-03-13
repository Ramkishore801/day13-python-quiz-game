print("Welcome to the Quiz Game!\n")

score = 0

# Question 1
answer = input("1. What is the capital of India? ")

if answer.lower() == "delhi" or answer.lower() == "new delhi":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The answer is New Delhi.\n")

# Question 2
answer = input("2. Which keyword is used to create a function in Python? ")

if answer.lower() == "def":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The answer is def.\n")

# Question 3
answer = input("3. What symbol is used for comments in Python? ")

if answer == "#":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The answer is #.\n")

print("Quiz Finished!")
print("Your score:", score, "/3")
