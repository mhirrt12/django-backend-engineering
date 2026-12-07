class Student:
    def __init__(self, name,age,department):
        self.name = name;
        self.age = age;
        self.department= department;
    def display_info(self):
        print(f"my name is {self.name} and {self.age} years old {self.department} student");
        
student1 = Student("kalidan",21,"sw");   
student2 = Student("sara",21,"sw");  
print(student1.display_info());
print(student2.display_info());