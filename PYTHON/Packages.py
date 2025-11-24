# 1. Class 1: Student
class Student:
    def __init__(self, name, roll_no):
        self.name = name      # Constructor
        self.roll_no = roll_no  # Constructor
    def displayStudent(self):
        print("Student Name:", self.name)
        print("Roll Number:", self.roll_no)
# 2. Class 2: Teacher
class Teacher:
    def __init__(self, name, subject):
        self.name = name       # Constructor
        self.subject = subject # Constructor
    def displayTeacher(self):
        print("Teacher Name:", self.name)
        print("Subject:", self.subject)
# 3. Main program
if __name__ == "__main__":
    # Create object for Student class and call method
    student1 = Student("Hrudai", 101)
    print("Calling Student class methods:")
    student1.displayStudent()
    print()
    # Create object for Teacher class and call method
    teacher1 = Teacher("Mr. Bojja", "Mathematics")
    print("Calling Teacher class methods:")
    teacher1.displayTeacher()
