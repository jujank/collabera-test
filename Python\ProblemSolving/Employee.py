'''2) Create a class called "Student". Let it have some attributes: 
id: int, name:String, marks: double. 
Have a constructor, getters, setters. 
Have another method that takes a list of 
students. And prints the topper student'''

from typing import List
class Employee:
    def __init__(self, id: int, name: str, marks: float):
        self.id = id
        self.name = name
        self.marks = marks

    def get_id(self):
        return self.id
    
    def set_id(self, id):
        self.id = id   

    def get_name(self):
        return self.name

    def set_name(self, name):
        self.name = name

    def get_marks(self):
        return self.marks

    def set_marks(self, marks):
        self.marks = marks 

    def find_topper(students):
        topper = students[0]

        for student in students:
            if student.get_marks() > topper.get_marks():
                topper = student
        
        print("Topper Student:")
        print("-ID:", topper.get_id())
        print("-Name:", topper.get_name())
        print("-Marks:", topper.get_marks())

# Example usage
students = [
    Employee(1, "Alice", 85.5),
    Employee(2, "Bob", 92.0),
    Employee(3, "Charlie", 78.0),
    Employee(4, "David", 95.0)
]

Employee.find_topper(students)