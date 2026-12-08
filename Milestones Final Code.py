class Student:
    def __init__(self, name, ID, grade):
        self.name = name
        self.ID = ID
        self.grade = grade

    def display_info(self):
        print(f"Name: {self.name}, ID: {self.ID}, Grade: {self.grade}")

student1 = Student("Omar", "2501238", 90)
student1.display_info()

class Student

  def _init_(self, name, student_id, grade):
        self.name = name
        self.student_id = student_id
        self.grade= grade
        self._grade= self._grade

  def get_grade(self):
   return list(self.__grades)

  def add_grade(self):
     if 0>=grade<=100:
        return "N/A"

  def calculate_grade(self):
     avg= sum(self._grades)/len(self._grades)
        if avg>=90:
           return "A"
        if avg>= 80:
           return "B"
        if avg>= 70:
           return "C"
        if avg>= 60:
           return "D"
           else:
             return "F"

  def calculate_average(self):
      if len(self.__grades)==0:
         return 0

  def display_info(self):
      print(self.name)
      print(self.student_id)
      print(self.grade)
      print(self.__grades)

Class under_graduate(student):
def __init__(self, name, student_id, grade, major)
super().__init__(self, name, student_id):
        self.name= name
        self.student_id= student_id
        self.grade= grade
        self.major= major

def display_info(self):
print("Student Name:", self.name)

print("Student ID:", self.student_id)

print("Grades:", self.grade)

print("major:", self.major)

Class graduate(student):
def __init__(self, name, student_id, grade, program_title)
super().__init__(self, name, student_id):
        self.name= name
        self.student_id= student_id
        self.grade= grade
        self.major= program_title

def display_info(self):
print("Student Name:", self.name)

print("Student ID:", self.student_id)

print("Grades:", self.grade)

print("program_title:", self.program_title)

undergraduate_M = UndergraduateStudent("Mohamed Sombol", 1016742, "Computer Engineering")
graduate_F = GraduateStudent("Katelynn Ramos Rios", 0671010, "Psychology")

undergraduate_M.add_grades (85)
undergraduate_M.add_grades (92)
undergraduate_M.add_grades (67)

graduate_F.add_grades (99)
graduate_F.add_grades (91)
graduate_F.add_grades (84)

undergraduate_M.display_info()
graduate_F.display_info()

def grades_sort(students):
    for i in range(len(students)):
        for j in range(len(students) - 1):
            if students[j].calculate_average() > students[j + 1].calculate_average():
                students[j], students[j + 1] = students[j + 1], students[j]

    return students


s1 = UndergraduateStudent("Omar Mohamed", 676767, "Electrical Engineering")
s2 = GraduateStudent("Katelynn Rios", 676910, "Psychology")
s3 = UndergraduateStudent("Mohamed avdol", 4236767, "Computer Science")


s1.add_grades(90)
s1.add_grades(87)
s1.add_grades(61)

s2.add_grades(100)
s2.add_grades(100)
s2.add_grades(67)

s3.add_grades(90)
s3.add_grades(95)
s3.add_grades(80)

students = [s1, s2, s3]

students = grades_sort(students)

for s in (students):
    s.display_info()
    def save_students(students, filename):
    with open(filename, "w") as f:
        for s in students:
            grades = ";".join(str(g) for g in s.get_grades())

            if isinstance(s, UndergraduateStudent):
                line = "Undergraduate," + s.name + "," + s.student_id + "," + s.major + "," + grades
            else:
                line = "Graduate," + s.name + "," + s.student_id + "," + s.program_title + "," + grades

            f.write(line + "\n")


def read_students(filename):
    students = []

    try:
        with open(filename, "r") as f:
            for line in f:
                data = line.strip().split(",")

                if data[0] == "Undergraduate":
                    s = UndergraduateStudent(data[1], data[2], data[3])
                else:
                    s = GraduateStudent(data[1], data[2], data[3])

                for g in data[4].split(";"):
                    s.add_grades(float(g))

                students.append(s)

    except FileNotFoundError:
        print("File not found")

    return students

s1 = UndergraduateStudent("Omar Mohamed", 676767, "Electrical Engineering")
s2 = GraduateStudent("Katelynn Rios", 676910, "Psychology")

s1.add_grades(90)
s1.add_grades(87)
s1.add_grades(61)

s2.add_grades(100)
s2.add_grades(100)
s2.add_grades(67)

students = [s1, s2]

save_students(students, "students.txt")

new_students = read_students("students.txt")

for s in new_students:
    s.display_info()

read_students("wrong.txt")

import unittest
import os

from Katelynn_Rios import Student
from Katelynn_Rios import UndergraduateStudent
from Katelynn_Rios import GraduateStudent
from Katelynn_Rios import save_students
from Katelynn_Rios import read_students


class TestStudent(unittest.TestCase):

    # Test 1: Calculate average with valid grades
    def test_calculate_average(self):
        student = Student("Katelynn Rios", 676710)

        student.add_grades(80)
        student.add_grades(90)
        student.add_grades(100)

        self.assertEqual(student.calculate_average(), 90)


    # Test 2: Invalid grades should be rejected
    def test_invalid_grades(self):
        student = Student("Katelynn Rios", 676710)

        student.add_grades(-1)
        student.add_grades(101)

        self.assertEqual(student.get_grades(), [])

        student.add_grades(0)
        student.add_grades(100)

        self.assertEqual(student.get_grades(), [0, 100])


    # Test 3: Student with no grades
    def test_no_grades(self):
        student = Student("Mohamed Sombol", 1010101)

        self.assertEqual(student.calculate_average(), 0)


    # Test 4: Read student information from file
    def test_read_students(self):
        student1 = UndergraduateStudent("Katelynn Rios", 676710, "Bachelors Degree in Psychology")
        student2 = GraduateStudent("Khaled kashmere", 202367, "Masters Degree in Azerbijan Technology")

        student1.add_grades(100)
        student1.add_grades(100)

        student2.add_grades(67)
        student2.add_grades(99)

        students = [student1, student2]

        save_students(students, "test_students.txt")

        saved_students = read_students("test_students.txt")

        self.assertEqual(len(saved_students), 2)

        self.assertEqual(saved_students[0].name, "Katelynn Rios")
        self.assertEqual(saved_students[0].get_grades(), [100.0, 100.0])

        self.assertEqual(saved_students[1].name, "Khaled Kashmere")
        self.assertEqual(saved_students[1].get_grades(), [67.0, 99.0])


    # Test 5: Missing file should not crash the program
    def test_missing_file(self):
        filename = "missing_students.txt"

        if os.path.exists(filename):
            os.remove(filename)

        students = read_students(filename)

        self.assertEqual(students, [])


if __name__ == "__main__":
    unittest.main()