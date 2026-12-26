numbers = []
numbers_over_10 = []
current_number = "none"
total = 0

while current_number != 0:
    current_number = int(input("Enter various numbers (enter 0 once all numbers are entered):"))
    numbers.append(current_number)
numbers.remove(0)

print("Numbers greater than 10:")
for number in numbers:
    if number > 10:
        print(number)
        numbers_over_10.append(number)

print("Total count of entered numbers:", len(numbers))

for number in numbers:
    total = total + number
print("Sum of all entered numbers:", total)

print("=====================")