ASSIGNMENT-2 – PYTHON PROGRAMS
      ****************
      Section 1: Lists
      ****************
# Program 1: Second Largest Distinct Element
n = int(input())
a = list(map(int, input().split()))
unique = list(set(a))
unique.sort(reverse=True)
if len(unique) >= 2:
    print(unique[1])
else:
    print(-1)

# Program 2: Rotate a List by K Positions
n = int(input())
a = list(map(int, input().split()))
k = int(input())
k = k % n
if k == 0:
    print(*a)
else:
    result = a[-k:] + a[:-k]
    print(*result)

# Program 3: Maximum Sum of a Contiguous Subarray
n = int(input())
a = list(map(int, input().split()))
max_sum = a[0]
current_sum = a[0]
for i in range(1, n):
    current_sum = max(a[i], current_sum + a[i])
    max_sum = max(max_sum, current_sum)
print(max_sum)
     *****************
     SECTION 2: TUPLES
     ******************
# Program 4: Find the Frequency of a Tuple Element
n = int(input())
t = tuple(map(int, input().split()))
x = int(input())
print(t.count(x))

# Program 5: Sort Students Based on Marks
n = int(input())
students = []
for i in range(n):
    name, marks = input().split()
    students.append((name, int(marks)))
students.sort(key=lambda x: (-x[1], x[0]))
for name, marks in students:
    print(name, marks)
     ****************
     SECTION 3: SETS
     ***************+
# Program 6: Find Common Elements Between Two Lists
n = int(input())
a = list(map(int, input().split()))
m = int(input())
b = list(map(int, input().split()))
s1 = set(a)
s2 = set(b)
result = sorted(s1.intersection(s2))
if len(result) == 0:
    print(-1)
else:
    print(*result)

# Program 7: Unique Elements Across Multiple Lists
n = int(input())
a = list(map(int, input().split()))
m = int(input())
b = list(map(int, input().split()))
s1 = set(a)
s2 = set(b)
result = sorted(s1.symmetric_difference(s2))
if len(result) == 0:
    print(-1)
else:
    print(*result)
     ************************
     SECTION 4: DICTIONARIES
     *************************
# Program 8: Word Frequency Counter
sentence = input().lower()
words = sentence.split()
freq = {}
for word in words:
    freq[word] = freq.get(word, 0) + 1
for word in sorted(freq):
    print(word, freq[word])

# Program 9: Find the Student with Highest Marks
n = int(input())
students = {}
for i in range(n):
    name, marks = input().split()
    students[name] = int(marks)
highest = max(students.values())
result = []
for name, marks in students.items():
    if marks == highest:
        result.append(name)
result.sort()
print(*result)

# Program 10: Merge Two Dictionaries
n = int(input())
d1 = {}
for i in range(n):
    name, quantity = input().split()
    d1[name] = int(quantity)
m = int(input())
d2 = {}
for i in range(m):
    name, quantity = input().split()
    d2[name] = int(quantity)
for name, quantity in d2.items():
    d1[name] = d1.get(name, 0) + quantity
for name in sorted(d1):
    print(name, d1[name])
     ******************
     SECTION 5: STRINGS
     ******************
# Program 11: Check Whether Two Strings Are Anagrams
s1 = input().lower().replace(" ", "")
s2 = input().lower().replace(" ", "")
if sorted(s1) == sorted(s2):
    print("Anagram")
else:
    print("Not Anagram")

# Program 12: First Non-Repeating Character
s = input()
freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1
found = False
for ch in s:
    if freq[ch] == 1:
        print(ch)
        found = True
        break
if not found:
    print(-1)

# Program 13: Reverse Words Without Reversing Characters
s = input()
words = s.split()
result = words[::-1]
print(" ".join(result))

# Program 14: Longest Substring Without Repeating Characters
s = input()
seen = set()
left = 0
max_length = 0
for right in range(len(s)):
    while s[right] in seen:
        seen.remove(s[left])
        left += 1
    seen.add(s[right])
    max_length = max(max_length, right - left + 1)
print(max_length)
      ********************
      SECTION 6: FUNCTIONS
      ********************
# Program 15: Prime Number Checker Using Functions
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
t = int(input())
for i in range(t):
    n = int(input())
    if is_prime(n):
        print("Prime")
    else:
        print("Not Prime")

# Program 16: Calculate the Factorial Using Recursion
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)
n = int(input())
print(factorial(n))

# Program 17: Calculate Employee Salary Using Different Arguments
def calculate_salary(basic, hra=None, da=None, bonus=0):
    if hra is None:
        hra = basic * 0.10
    if da is None:
        da = basic * 0.05
    total = basic + hra + da + bonus
    return total
basic = int(input())
hra = int(input())
da = int(input())
bonus = int(input())
print(calculate_salary(basic, hra, da, bonus))

# Program 18: Find the Sum of Any Number of Arguments
def calculate_sum(*args):
    total = 0
    for i in args:
        total += i
    return total
n = int(input())
numbers = list(map(int, input().split()))
print(calculate_sum(*numbers))

# Program 19: Student Details Using Keyword Arguments
def student_details(**kwargs):
    for key in sorted(kwargs):
        print(key + ":", kwargs[key])
student_details(name="Anu", branch="AI", year="Final", college="BITS")
    ****************************
     SECTION 7: LAMBDA FUNCTIONS
    ****************************
# Program 20: Sort Numbers Based on Their Last Digit
n = int(input())
a = list(map(int, input().split()))
result = sorted(a, key=lambda x: (abs(x) % 10, x))
print(*result)

# Program 21: Filter Even Numbers Using Lambda
n = int(input())
a = list(map(int, input().split()))
result = list(filter(lambda x: x % 2 == 0, a))
if result:
    print(*result)
else:
    print("Empty")

# Program 22: Transform a List Using Lambda and Map
n = int(input())
a = list(map(int, input().split()))
result = list(map(lambda x: x * x, a))
print(*result)

# Program 23: Rank Employees Based on Salary
n = int(input())
employees = []
for i in range(n):
    name, salary = input().split()
    employees.append((name, int(salary)))
result = sorted(employees, key=lambda x: (-x[1], x[0]))
for name, salary in result:
    print(name,salary)
***************************************************
SECTION 8: COMPANY-LEVEL MIXED CODING CHALLENGES
***************************************************
# Program 24: Find Duplicate Elements in a List
n = int(input())
a = list(map(int, input().split()))
duplicates = []
for i in a:
    if a.count(i) > 1 and i not in duplicates:
        duplicates.append(i)
duplicates.sort()
if duplicates:
    print(*duplicates)
else:
    print(-1)

# Program 25: Group Words by Their First Character
n = int(input())
words = input().split()
groups = {}
for word in words:
    key = word[0].lower()
    groups.setdefault(key, []).append(word)
for key in sorted(groups):
    print(key + ":", *sorted(groups[key], key=str.lower))

# Program 26: Find the Most Frequent Element
n = int(input())
a = list(map(int, input().split()))
freq = {}
for i in a:
    freq[i] = freq.get(i, 0) + 1
result = min(freq, key=lambda x: (-freq[x], x))
print(result)

# Program 27: Apply Discount to Products
n = int(input())
products = {}
for i in range(n):
    name, price = input().split()
    products[name] = float(price)
discount = float(input())
result = map(
    lambda x: (x[0], x[1] * (1 - discount / 100)),
    products.items()
)
for name, price in sorted(result):
    print(name, format(price, ".2f"))

# Program 28: Balanced Parentheses
s = input()
stack = []
pairs = {')': '(', '}': '{', ']': '['}
balanced = True
for ch in s:
    if ch in '({[':
        stack.append(ch)
    elif ch in ')}]':
        if not stack or stack[-1] != pairs[ch]:
            balanced = False
            break
        stack.pop()
if balanced and not stack:
    print("Balanced")
else:
    print("Not Balanced")