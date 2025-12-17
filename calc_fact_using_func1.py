# Calculatting factorial using a function

def factorial(num):
    if num == 0 or num == 1:
        return 1
    else:
        return num * factorial(num-1)

num = int(input("Enter a number: "))
if num < 0:
    print("We cannot calculate the factorial of a negative number")
else:
    print(f"Factorial of {num} is: {factorial(num)}")