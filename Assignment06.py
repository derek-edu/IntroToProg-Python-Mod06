# ------------------------------------------------------------------------------------------ #
# Title: Assignment06
# Desc: This assignment demonstrates using functions
# with structured error handling
# Change Log: (Who, When, What)
# Derek Lau,2026-02-25,Created Script
# ------------------------------------------------------------------------------------------ #
import json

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
# Define the Data Constants
# FILE_NAME: str = "Enrollments.csv"
FILE_NAME: str = "Enrollments.json"

# Define the Data Variables and constants
# student_first_name: str = ''  # Holds the first name of a student entered by the user.
# student_last_name: str = ''  # Holds the last name of a student entered by the user.
# course_name: str = ''  # Holds the name of a course entered by the user.
# student_data: dict = {}  # one row of student data
# file = None  # Holds a reference to an opened file.

# commented out all other global variables
students: list = []  # a table of student data
menu_choice: str = ''  # Hold the choice made by the user.


# Processing --------------------------------------- #
class FileProcessor:
    """
    A collection of processing layer functions that work with JSON files

    ChangeLog: (Who, When, What)
    Derek Lau,2026-02-25,Created Class
    Derek Lau,2026-02-25,Added read_data_to_file function
    Derek Lau,2026-02-25,Added write_data_to_file function
    """

    @staticmethod
    def read_data_from_file(file_name: str, student_data: list):
        """ This function reads from the JSON file

        ChangeLog: (Who, When, What)
        Derek Lau,2026-02-25,Created Function

        :return: student data in the file
        """
        file = None

        try:
            file = open(file_name, "r")
            student_data = json.load(file)
        except FileNotFoundError as e:
            IO.output_error_messages("Text file must exist before running this script!", e)
        except json.JSONDecodeError as e:
            IO.output_error_messages("JSON file exists but the data is invalid!", e)
        except Exception as e:
            IO.output_error_messages("There was a non-specific error!", e)
        finally:
            # Check if a file object exists and is still open
            if file is not None and file.closed == False:
                file.close()
        return student_data

    @staticmethod
    def write_data_to_file(file_name: str, student_data: list):
        """ This function writes student info into the JSON file

        ChangeLog: (Who, When, What)
        Derek Lau,2026-02-25,Created Function

        :return: None
        """
        file = None
        try:
            file = open(file_name, "w")
            json.dump(student_data, file, indent=2)
            print("The following data was saved to file!")
            print("-" * 50)
            # for student in student_data:
            #     print(f'Student {student["FirstName"]} '
            #           f'{student["LastName"]} is enrolled in {student["CourseName"]}')
            for student in student_data:
                print(f'{student["FirstName"]},{student["LastName"]},{student["CourseName"]}')
            print("-" * 50)
        except TypeError as e:
            IO.output_error_messages("Please check that the data is a valid JSON format", e)
        except Exception as e:
            IO.output_error_messages("There was a non-specific error!", e)
        finally:
            # Check if a file object exists and is still open
            if file is not None and file.closed == False:
                file.close()


# Presentation --------------------------------------- #
class IO:
    """
    A collection of presentation layer functions that manage user input and output

    ChangeLog: (Who, When, What)
    Derek Lau,2026-02-25,Created Class
    Derek Lau,2026-02-25,Added output_error_messages function
    Derek Lau,2026-02-25,Added output_menu function
    Derek Lau,2026-02-25,Added input_menu_choice function
    Derek Lau,2026-02-25,Added output_student_courses function
    Derek Lau,2026-02-25,Added input_student_data function
    """

    @staticmethod
    def output_error_messages(message: str, error: Exception = None):
        """ This function displays a custom error messages to the user

        ChangeLog: (Who, When, What)
        Derek Lau,2026-02-25,Created Function

        :return: None
        """
        print(message, end="\n\n")
        if error is not None:
            print("-- Technical Error Message -- ")
            print(error, error.__doc__, type(error), sep='\n')

    @staticmethod
    def output_menu(menu: str):
        """ This function displays the menu of choices to the user

        ChangeLog: (Who, When, What)
        Derek Lau,2026-02-25,Created Function

        :return: None
        """
        print()  # Adding extra space to make it look nicer.
        print(menu)
        print()  # Adding extra space to make it look nicer.

    @staticmethod
    def input_menu_choice():
        """ This function gets a menu choice from the user

        ChangeLog: (Who, When, What)
        Derek Lau,2026-02-25,Created Function

        :return: string with the users choice
        """
        choice = "0"
        try:
            choice = input("Enter your menu choice number: ")
            if choice not in ("1", "2", "3", "4"):  # Note these are strings
                raise Exception("Please, choose only 1, 2, 3, or 4")
        except Exception as e:
            IO.output_error_messages(e.__str__())  # Not passing e to avoid the technical message
        return choice

    @staticmethod
    def output_student_courses(student_data: list):
        """ This function shows the student info collected

        ChangeLog: (Who, When, What)
        Derek Lau,2026-02-25,Created Function

        :return: None
        """
        # Process the data to create and display a custom message
        print("-" * 50)
        # for student in student_data:
        #     print(f'Student {student["FirstName"]} '
        #           f'{student["LastName"]} is enrolled in {student["CourseName"]}')
        for student in student_data:
            print(f'{student["FirstName"]},{student["LastName"]},{student["CourseName"]}')
        print("-" * 50)

    @staticmethod
    def input_student_data(student_data: list):
        """ This function collects new student info

        ChangeLog: (Who, When, What)
        Derek Lau,2026-02-25,Created Function

        :return: student data recorded
        """
        try:
            student_first_name = input("Enter the student's first name: ")
            if not student_first_name.isalpha():
                raise ValueError("The first name should not contain numbers.")
            student_last_name = input("Enter the student's last name: ")
            if not student_last_name.isalpha():
                raise ValueError("The last name should not contain numbers.")
            course_name = input("Please enter the name of the course: ")
            student = {"FirstName": student_first_name,
                       "LastName": student_last_name,
                       "CourseName": course_name}
            student_data.append(student)
            print(f"\nYou have registered {student_first_name} {student_last_name} for {course_name}.")
        except ValueError as e:
            IO.output_error_messages("That value is not the correct type of data!", e)
        except Exception as e:
            IO.output_error_messages("There was a non-specific error!", e)
        return student_data


# When the program starts, read the file data into a list of lists (table)
# Extract the data from the file
students = FileProcessor.read_data_from_file(file_name=FILE_NAME, student_data=students)

# Present and Process the data
while True:

    # Present the menu of choices
    IO.output_menu(menu=MENU)
    menu_choice = IO.input_menu_choice()

    # Input user data
    if menu_choice == "1":  # This will not work if it is an integer!
        students = IO.input_student_data(student_data=students)
        continue

    # Present the current data
    elif menu_choice == "2":
        IO.output_student_courses(student_data=students)
        continue

    # Save the data to a file
    elif menu_choice == "3":
        FileProcessor.write_data_to_file(file_name=FILE_NAME, student_data=students)
        continue

    # Stop the loop
    elif menu_choice == "4":
        break  # out of the loop

input('\nPress enter to close the program...')
