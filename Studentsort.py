"""
File: studentsort.py
Puts Student objects in a list, shuffles it, sorts it, and displays them.
"""

import random
from student import Student


def main():
    """Shuffles and then sorts a list of students."""
    # Each item holds a name followed by three scores
    data = [("Maria", 88, 92, 79),
            ("Ken", 70, 65, 81),
            ("Zoe", 95, 90, 98),
            ("Ann", 82, 79, 91),
            ("Luis", 60, 75, 68)]

    # Build a Student object for each item and put it in a list
    students = []
    for item in data:
        student = Student(item[0], 3)
        student.setScore(1, item[1])
        student.setScore(2, item[2])
        student.setScore(3, item[3])
        students.append(student)

    # Mix up the order of the list
    random.shuffle(students)
    print("After shuffling:")
    for student in students:
        print(student)

    # sort() puts the students in order by name (it uses the < operator)
    students.sort()
    print("\nAfter sorting:")
    for student in students:
        print(student)


if __name__ == "__main__":
    main()