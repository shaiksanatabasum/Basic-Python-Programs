
# PROGRAM 1: ARITHMETIC OPERATIONS

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Sum:", a + b)
print("Difference:", a - b)
print("Product:", a * b)

if b != 0:
    print("Quotient:", a / b)
else:
    print("Cannot divide by zero")


# PROGRAM 2: POSITIVE, NEGATIVE OR ZERO

n = int(input("Enter number: "))

if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")


# PROGRAM 3: EVEN OR ODD USING BITWISE AND

n = int(input("Enter number: "))

if n & 1:
    print("Odd")
else:
    print("Even")


# PROGRAM 4: LARGEST OF THREE NUMBERS

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest:", a)
elif b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)


# PROGRAM 5: LEAP YEAR

year = int(input("Enter year: "))

if year % 400 == 0:
    print("Leap Year")
elif year % 100 == 0:
    print("Not a Leap Year")
elif year % 4 == 0:
    print("Leap Year")
else:
    print("Not a Leap Year")


# PROGRAM 6: MULTIPLICATION TABLE

n = int(input("Enter number: "))

i = 1
while i <= 10:
    print(n, "x", i, "=", n * i)
    i += 1


# PROGRAM 7: FACTORIAL OF A NUMBER

n = int(input("Enter number: "))

fact = 1
i = 1

if n < 0:
    print("Not possible")
else:
    while i <= n:
        fact = fact * i
        i += 1
    print("Factorial:", fact)


# PROGRAM 8: PRIME NUMBER

n = int(input("Enter number: "))

if n <= 1:
    print("Not Prime")
else:
    i = 2
    flag = 0

    while i < n:
        if n % i == 0:
            flag = 1
            break
        i += 1

    if flag == 0:
        print("Prime")
    else:
        print("Not Prime")


# PROGRAM 9: PATTERN PRINTING

n = int(input("Enter rows: "))

# TRIANGLE
print("Triangle")
for i in range(1, n + 1):
    for j in range(i):
        print("*", end=" ")
    print()

# INVERTED TRIANGLE
print("Inverted Triangle")
for i in range(n, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()

# RECTANGLE
print("Rectangle")
for i in range(n):
    for j in range(n):
        print("*", end=" ")
    print()

# TRAPEZIUM
print("Trapezium")
for i in range(n):
    for j in range(n + i):
        print("*", end=" ")
    print()

# RHOMBUS
print("Rhombus")
for i in range(n):
    for j in range(n - i - 1):
        print(" ", end=" ")
    for j in range(n):
        print("*", end=" ")
    print()


# PROGRAM 10: REVERSE, PALINDROME AND ARMSTRONG

n = int(input("Enter number: "))

temp = n
rev = 0

while temp > 0:
    digit = temp % 10
    rev = rev * 10 + digit
    temp = temp // 10

print("Reverse:", rev)

if n == rev:
    print("Palindrome")
else:
    print("Not Palindrome")

temp = n
count = 0

if temp == 0:
    count = 1

while temp > 0:
    count += 1
    temp //= 10

temp = n
total = 0

while temp > 0:
    digit = temp % 10
    power = 1
    i = 1

    while i <= count:
        power *= digit
        i += 1

    total += power
    temp //= 10

if total == n:
    print("Armstrong")
else:
    print("Not Armstrong")


# PROGRAM 11: ELECTRICITY BILL CALCULATOR

units = int(input("Enter electricity units consumed: "))

if units < 0:
    print("Invalid units")

elif units <= 100:
    bill = units * 2
    print("Total Bill: Rs.", bill)

elif units <= 200:
    bill = 200 + (units - 100) * 3
    print("Total Bill: Rs.", bill)

elif units <= 300:
    bill = 500 + (units - 200) * 5
    print("Total Bill: Rs.", bill)

elif units <= 400:
    bill = 1000 + (units - 300) * 7
    print("Total Bill: Rs.", bill)

else:
    bill = 1700 + (units - 400) * 8
    print("Total Bill: Rs.", bill)
