# "for" Loop Practice
points = 0
index = 0
questions = ["How much is 2 + 2?", "How much is 5 * 3?", "How much is 10 - 4?"]
correct_answers = ["4", "15", "6"]

for question in questions:
    answer = input(question).strip()
    if answer == correct_answers[index]:
        points = points + 1
    index = index + 1

print("Your score:", points, "out of 3")

if points == 3:
    print("Perfect!")
elif points == 2:
    print("Well done!")
elif points == 1:
    print("Practice a bit more.")
else:
    print("Try again.")

print("=====================")

numbers = []
small_numbers = []
big_numbers = []
while True:
    number = float(input("Enter any number then enter 0 when all numbers are entered:"))
    if number != 0:
        numbers.append(number)
    else:
        break

for number in numbers:
    if number > 10:
        big_numbers.append(number)
    else:
        small_numbers.append(number)

print("Numbers bigger than 10:", big_numbers)
print("Numbers smaller or equal to 10:", small_numbers)
print("You've entered", len(numbers), "numbers.")

print("=====================")