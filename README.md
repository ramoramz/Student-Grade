Student Management System

System Description
The Student Management System is a Python-based application designed to manage student information and academic grades. The system uses Object-Oriented Programming (OOP) principles to organize student records, calculate academic performance, and store information for future use.

The application supports two types of students:

Undergraduate Students: Students enrolled in undergraduate programs, with their major recorded.

Graduate Students: Students enrolled in graduate programs, with their program title recorded.

The system allows users to add grades, calculate average grades, determine letter grades, display student information, sort students according to their academic performance, and save or retrieve student records from text files.

Main Features

Student registration and information management.

Grade entry and validation (0–100).

Automatic average grade calculation.

Letter grade classification (A, B, C, D, F).

Sorting students by average grades.

Saving student records to text files.

Reading previously saved student records.

Automated testing using Python's unittest library 2. Code Breakdown

2.1 Student Class

The Student class is the main class of the application. It stores basic student information and provides methods to manage academic grades.

Main attributes:

name: Student's name.

student_id: Unique student identification number.

grades: A list containing the student's grades.

Main methods:

add_grades(): Adds a grade after checking that it is within the valid range.

get_grades(): Returns the student's grades.

calculate_average(): Calculates the average of all recorded grades.

calculate_grade(): Converts the average into a letter grade.

display_info(): Displays the student's information and grades.

2.2 UndergraduateStudent Class

This class inherits from the Student class.

It adds the following attribute:

major: The undergraduate student's field of study.

It also includes a display_info() method to display the student's name, ID, grades, and major.

2.3 GraduateStudent Class

This class also inherits from the Student class.

It adds the following attribute:

program_title: The graduate student's academic program.

It includes a display_info() method to display the student's information and program title.

2.4 Grade Sorting Function

The grades_sort(students) function sorts students according to their calculated average grades.

It uses the Bubble Sort algorithm, comparing adjacent students and swapping their positions when necessary.

The result is a list sorted in ascending order, from the lowest average to the highest average.

2.5 File Management

The system uses text files to store student information.

save_students(students, filename)

Opens a text file in write mode.

Stores each student's information.

Separates student information using commas.

Separates individual grades using semicolons.

read_students(filename)

Opens and reads a previously saved file.

Identifies whether each student is an undergraduate or graduate.

Recreates the appropriate student object.

Restores the student's grades.

Handles missing files using FileNotFoundError.

2.6 Automated Testing

The project uses Python's built-in unittest library to test important system functions.

The tests cover:

Calculating the average of valid grades.

Rejecting grades outside the 0–100 range.

Handling students without recorded grades.

Reading and restoring student information from a file.

Handling missing files without crashing the program.

Usage Instructions
Requirements

Python 3.x

A Python IDE or code editor (Visual Studio Code, PyCharm, or IDLE).

No external Python libraries are required for the main application.

Installation

Download or clone the project repository from GitHub.

Extract the project files if downloaded as a ZIP archive.

Open the project folder in your preferred Python IDE.

Ensure the main Python module and testing file are in the correct locations.
