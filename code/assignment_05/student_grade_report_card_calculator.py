"""
Assignment 5: Student Grade & Report Card Calculator
Student Grade & Report Card Calculator

Problem Statement:
Store the marks of several students, calculate each student's average and
grade, and display a report card for each.
"""

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks          # list of integers

    def calculate_average(self):
        total = 0
        for mark in self.marks:
            total += mark
        return total / len(self.marks)

    def get_grade(self):
        avg = self.calculate_average()
        # Return a simple grade based on average
        if avg >= 80:
            return "A"
        elif avg >= 60:
            return "B"
        elif avg >= 50:
            return "C"
        else:
            return "Fail"

    def display_report(self):
        avg = self.calculate_average()
        grade = self.get_grade()
        print("-" * 35)
        print(f"Student Name  : {self.name}")
        print(f"Marks         : {self.marks}")
        print(f"Average Marks : {avg:.2f}")
        print(f"Grade         : {grade}")


# Create Student objects and loop through them
student1 = Student("Risa", [95, 90, 98])
student2 = Student("Karan", [65, 65, 72])
student3 = Student("Harsh", [45, 50, 55])

students = [student1, student2, student3]

for student in students:
    student.display_report()
print("-" * 35)
