class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Method inside the class
    def introduce(self):
        return f"Hello, my name is {self.name} and I am {self.age} years old."


# Example usage
student1 = Student("Emperor", 10)
print(student1.introduce())
