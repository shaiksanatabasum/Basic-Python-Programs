
students = {}
# Accept names and marks of 10 students
for i in range(10):
    name = input("Enter student name: ")
    marks = float(input("Enter marks: "))
    students[name] = marks
# Calculate total and average
total = sum(students.values())
average = total / len(students)
# Find highest and lowest scorers
highest = max(students, key=students.get)
lowest = min(students, key=students.get)
# Display report
print("\nStudent Performance Report")
print("Total Marks:", total)
print("Class Average:", average)
print("Highest Scorer:", highest)
print("Lowest Scorer:", lowest)
# Students scoring above 75
print("\nStudents scoring above 75:")
for name, marks in students.items():
    if marks > 75:
        print(name)
# Sort students based on marks
print("\nStudents Sorted by Marks:")
sorted_students = sorted(
    students.items(),
    key=lambda x: x[1],
    reverse=True
)
for name, marks in sorted_students:
    print(name, ":", marks)

Output:
Student Performance Report
Total Marks: 785
Class Average: 78.5
Highest Scorer: Student A
Lowest Scorer: Student B
Students scoring above 75:
Student A
Student C
Student D
Students Sorted by Marks:
Student A : 95
Student C : 88
Student D : 82
...