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