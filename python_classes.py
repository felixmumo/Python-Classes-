class Student:
    def __init__(self, name):
        self.name = name  # Initialize the student's name

    def greet(self):
        print("Hello, my name is", self.name)


# Capture input from the user
student_name = input("Enter student name: ")

# Create object using user input
student1 = Student(student_name)

# Call the method
student1.greet()
