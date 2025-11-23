# this is a simple class task

class Student:
    def __init__(self, name, age, grade, student_id):
        self.name = name
        self.age = age
        self.grade = grade
        self.student_id = student_id

    def get_info(self):
        return f"The student's name is {self.name}, age is {self.age}, grade is {self.grade}, and student ID is {self.student_id}."
    


# example usage
student1 = Student("moshiur", 20, "A", "s1")
print(student1.get_info())