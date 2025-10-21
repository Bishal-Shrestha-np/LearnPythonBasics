# Input and Output Functions in Python 👇

name = input("Enter your name: ")
age = int(input("Enter your age: "))
print("Hello", name, "you are", age, "years old")
height = float(input("Enter your height in meters: "))
is_student = input("Are you a student? (yes/no): ").lower() == 'yes'
print("Height:", height, "meters")
print("Is Student:", is_student)
# Variable Types in Python 👇
person = {"name": name, "age": age, "height": height, "is_student": is_student}
tuple_example = (name, age, height, is_student)
set_example = {name, age, height, is_student}
print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is Student:", is_student)
print("Person Dictionary:", person)
print("Tuple Example:", tuple_example)
print("Set Example:", set_example)
# Print the types of the variables
 
print("Type of name:", type(name))
print("Type of age:", type(age))
print("Type of height:", type(height))
print("Type of is_student:", type(is_student))

