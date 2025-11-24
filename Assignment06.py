# ------------------------------------------------------------------------------------------ #
# Title: Assignment06
# Desc: This assignment demonstrates using functions
# with structured error handling
# Change Log: (Who, When, What)
#   RRoot,1/1/2030,Created Script
#   Serena del Banco,11/23/25,Created Script
# ------------------------------------------------------------------------------------------ #
import json
import _io

# Define the Data Constants
MENU: str = '''
---- Course Registration Program ----
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''
FILE_NAME: str = "Enrollments.json"

# Define the Data Variables
menu_choice: str = ''
students: list = []
file = _io.TextIOWrapper  # Holds a reference to an opened file.

class FileProcessor:
    '''A collection of processing layer function that work with Json files.

        ChangeLog: (Who, When, What)
        Serena del Banco, 11/23/25, Created Class
        Serena del Banco, 11/23/25, Added a function to read data from a file
        Serena del Banco, 11/23/25, Added a function to write data into a file
        '''

    @staticmethod
    def read_data_from_file(file_name: str, student_table: list) -> list[dict[str, str, str]]:
        '''This function reads a json file and returns a list of student data.

        ChangeLog: (Who, When, What)
        Serena del Banco, 11/23/25, Created Function

        :return: student_table: list
        '''
        file: TextIO = None
        try:
            file = open(file_name, "r")
            student_table = json.load(file)
            file.close()
        except Exception as e:
            IO.output_error_messages(e.__str__())
        finally:
            if file.closed == False:
                file.close()
        return student_table

    @staticmethod
    def write_data_to_file(file_name: str, student_table: list):
        '''This function writes student data into a json file.

        ChangeLog: (Who, When, What)
        Serena del Banco, 11/23/25, Created Function

        :return: None
        '''
        try:
            file = open(FILE_NAME, "w")
            json.dump(students, file, indent=2)
            file.close()
            print("The following data was saved to file!")
            for student in students:
                print(f'Student {student["FirstName"]} '
                      f'{student["LastName"]} is enrolled in {student["CourseName"]}')
        except Exception as e:
            IO.output_error_messages(e.__str__())
        finally:
            if file.closed == False:
                file.close()


class IO:
    '''A collection of presentation layer functions that manage user input and output
        ChangeLog: (Who, When, What)
        Serena del Banco, 11/23/25, Created Class
        Serena del Banco, 11/23/25, Added a function to display error messages to the user
        Serena del Banco, 11/23/25, Added a function to display menu options to the user
        Serena del Banco, 11/23/25, Added a function to prompt the user to enter a menu choice
        Serena del Banco, 11/23/25, Added a function to prompt the user to register for a class
        Serena del Banco, 11/23/25, Added a function to display the current student data
        '''

    @staticmethod
    def output_error_messages(message: str, error: Exception = None):
        '''This function displays error messages to the user.

        ChangeLog: (Who, When, What)
        Serena del Banco, 11/23/25, Created Function

        :return: None
        '''
        print(message, end='\n\n')
        if error is not None:
            print("-- Technical Error Message -- ")
            print(error, error.__doc__, type(error), sep='\n')

    @staticmethod
    def output_menu(menu: str):
        '''This function displays menu options to the user.

        ChangeLog: (Who, When, What)
        Serena del Banco, 11/23/25, Created Function

        :return: None
        '''
        print(menu)

    @staticmethod
    def input_menu_choice():
        '''This function prompts the user to enter a menu choice.

        ChangeLog: (Who, When, What)
        Serena del Banco, 11/23/25, Created Function

        :return: choice: str
        '''
        choice = '0'
        try:
            choice = input('What would you like to do? ')
            if choice not in ('1','2','3','4'):
                raise Exception('Please choose only 1, 2, 3, or 4')
        except Exception as e:
            IO.output_error_messages(e.__str__())
        return choice

    @staticmethod
    def input_student_data(student_table: list):
        '''This function prompts the user to register for a class by inputting their
        first name, last name, and course name. This info is then stored into student_table

        ChangeLog: (Who, When, What)
        Serena del Banco, 11/23/25, Created Function

        :return: student_table: list
        '''
        try:
            student_first_name = input("Enter the student's first name: ")
            if not student_first_name.isalpha():
                raise ValueError("The first name should not contain numbers.")
            student_last_name = input("Enter the student's last name: ")
            if not student_last_name.isalpha():
                raise ValueError("The last name should not contain numbers.")
            course_name = input("Please enter the name of the course: ")
            student_row = {"FirstName": student_first_name,"LastName": student_last_name,"CourseName": course_name}
            student_table.append(student_row)
        except Exception as e:
            IO.output_error_messages(e.__str__())
        return student_table

    @staticmethod
    def output_student_courses(student_table: list):
        '''This function displays student course info to the user.

        ChangeLog: (Who, When, What)
        Serena del Banco, 11/23/25, Created Function

        :return: None
        '''
        try:
            for student_row in student_table:
                print(f'Student {student_row["FirstName"]} '
                      f'{student_row["LastName"]} is enrolled in {student_row["CourseName"]}')
        except Exception as e:
            IO.output_error_messages(e.__str__())

students = FileProcessor.read_data_from_file(file_name=FILE_NAME, student_table=students)

while True:
    IO.output_menu(menu=MENU)
    menu_choice = IO.input_menu_choice()
    if menu_choice == '1':
        students = IO.input_student_data(student_table=students)
        continue
    elif menu_choice == '2':
        IO.output_student_courses(student_table=students)
        continue
    elif menu_choice == '3':
        FileProcessor.write_data_to_file(file_name=FILE_NAME, student_table=students)
        continue
    elif menu_choice == '4':
        break
    else:
        print("Please enter a valid option.")


