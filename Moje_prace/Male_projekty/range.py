for number in range(1, 21):
    print(number)

print("=====================")   

for number in range(2, 31, 2):
    print(number)

print("=====================")

for number in range(50, -1, -5):
    print(number)

print("=====================")

number = int(input("Enter any number:"))
multiply_to = int(input("Up to what number do you want to multiply?"))

for multiplier in range(1, multiply_to + 1):
    print(number, "x", multiplier, "=", number * multiplier)

print("=====================")