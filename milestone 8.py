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