class Student:
    """Stores a student's details and manages their grades."""

    def __init__(self, name, student_id):
        self.name = name
        self.student_id = str(student_id)
        self.__grades = []

    def get_grades(self):
        """Return a copy of the student's grades."""
        return list(self.__grades)

    def add_grades(self, grade):
        """Add a grade only if it is between 0 and 100."""
        try:
            grade = float(grade)
        except (TypeError, ValueError):
            return False

        if 0 <= grade <= 100:
            self.__grades.append(grade)
            return True

        return False

    def calculate_average(self):
        """Return the average grade, or 0 if there are no grades."""
        if not self.__grades:
            return 0

        return sum(self.__grades) / len(self.__grades)

    def calculate_grade(self):
        """Convert the average into a letter grade."""
        average = self.calculate_average()

        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"

    def display_info(self):
        print("Student Name:", self.name)
        print("Student ID:", self.student_id)
        print("Grades:", self.__grades)
        print("Average:", round(self.calculate_average(), 2))
        print("Letter Grade:", self.calculate_grade())


class UndergraduateStudent(Student):
    """Represents an undergraduate student."""

    def __init__(self, name, student_id, major):
        super().__init__(name, student_id)
        self.major = major

    def display_info(self):
        super().display_info()
        print("Major:", self.major)


class GraduateStudent(Student):
    """Represents a graduate student."""

    def __init__(self, name, student_id, program_title):
        super().__init__(name, student_id)
        self.program_title = program_title

    def display_info(self):
        super().display_info()
        print("Program:", self.program_title)


def grades_sort(students):
    """Sort students by average grade, from lowest to highest."""
    for i in range(len(students)):
        for j in range(len(students) - 1):
            if students[j].calculate_average() > students[j + 1].calculate_average():
                students[j], students[j + 1] = students[j + 1], students[j]

    return students


def save_students(students, filename):
    """Save student records to a text file."""
    with open(filename, "w", encoding="utf-8") as file:
        for student in students:
            grades = ";".join(str(grade) for grade in student.get_grades())

            if isinstance(student, UndergraduateStudent):
                student_type = "Undergraduate"
                program = student.major
            elif isinstance(student, GraduateStudent):
                student_type = "Graduate"
                program = student.program_title
            else:
                continue

            # Use a tab separator so commas in names/programs do not break records.
            file.write(
                f"{student_type}\t{student.name}\t{student.student_id}\t"
                f"{program}\t{grades}\n"
            )


def read_students(filename):
    """Load student records from a text file."""
    students = []

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                data = line.rstrip("\n").split("\t")

                if len(data) != 5:
                    continue

                student_type, name, student_id, program, grades_text = data

                if student_type == "Undergraduate":
                    student = UndergraduateStudent(name, student_id, program)
                elif student_type == "Graduate":
                    student = GraduateStudent(name, student_id, program)
                else:
                    continue

                if grades_text:
                    for grade in grades_text.split(";"):
                        student.add_grades(grade)

                students.append(student)

    except FileNotFoundError:
        print("File not found:", filename)

    return students


if __name__ == "__main__":
    s1 = UndergraduateStudent("Omar Mohamed", 676767, "Electrical Engineering")
    s2 = GraduateStudent("Katelynn Rios", 676910, "Psychology")
    s3 = UndergraduateStudent("Mohamed Avdol", 4236767, "Computer Science")

    s1.add_grades(90)
    s1.add_grades(87)
    s1.add_grades(61)

    s2.add_grades(100)
    s2.add_grades(100)
    s2.add_grades(67)

    s3.add_grades(90)
    s3.add_grades(95)
    s3.add_grades(80)

    students = grades_sort([s1, s2, s3])

    print("STUDENTS SORTED BY AVERAGE")
    for student in students:
        student.display_info()
        print("-" * 30)

    save_students(students, "students.txt")
    print("Student records saved to students.txt.")
