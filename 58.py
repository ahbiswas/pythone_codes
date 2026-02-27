students = {
    "Rahul": 45,
    "Priya": 78,
    "Asif": 92,
    "Riya": 55,
    "Amit": 38
}
print("Students with marks above 50:")
for name, marks in students.items():
    if marks > 50:
        print(f"{name} - {marks}")
total_marks = sum(students.values())
average = total_marks / len(students)
print("\nAverage mark of the class:", average)
# # Create an empty dictionary
# students = {}
# # Take input for 5 students
# for i in range(5):
#     name = input(f"Enter name of student {i+1}: ")
#     marks = float(input(f"Enter marks of {name}: "))
#     students[name] = marks
