print("How many scrores do you want to enter?")
num_scores = int(input())
print("Enter the scores:")
print("(Enter each score on a new line)")
scores = []  # list of scores
# Using a while loop to get user input
count = 0
while count < num_scores:  # Loop until the count reaches num_scores
    score = float(input())  # Get score from user
    scores.append(score)  # Adds the score to list
    count += 1
average = sum(scores) / num_scores  # Calculate average
print("The average score is:", average)
if average >= 90:
    print("Your grade is: A, Great job!")
elif average >= 80:
    print("Your grade is: B Good Job!")
elif average >= 70:
    print("Your grade is: C Good Job, but you can do much better!")
elif average >= 60:
    print("Your grade is: D, Please see me after class")
else:
    print("Your grade is: F, Please see me after class")
print("GRADE AVERAGES REPORT")
print("Score Summary")
print("Number of scores entered:", num_scores)
print("Scores entered:", scores)
print("Average score:", average)
