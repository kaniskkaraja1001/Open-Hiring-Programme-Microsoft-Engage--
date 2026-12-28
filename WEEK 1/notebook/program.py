n = int(input("Enter a number: "))

if n % 2 == 0:
    print("Even number")
else:
    print("Odd number")


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print("Largest number:", a)
else:
    print("Largest number:", b)


n = int(input("Enter a number: "))

if n > 0:
    print("Positive number")
elif n < 0:
    print("Negative number")
else:
    print("Zero")


n = int(input("Enter the limit: "))

for i in range(1, n + 1):
    print(i)


n = int(input("Enter the limit: "))

total = 0

for i in range(1, n + 1):
    total = total + i

print("Sum =", total)
