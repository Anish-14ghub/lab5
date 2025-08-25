class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def show_details(self):
        print(f"Name: {self.name}, Marks: {self.marks}")
s1 = Student("Ram", 85)
s2 = Student("Sita", 92)
s3 = Student("Hari", 76)
s1.show_details()
s2.show_details()
s3.show_details()
