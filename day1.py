
name = "Bishal" # ,'python'  hamle jasto arko string comma deyara lekim teyo tuple huncha string :Text data enclosed in quotes
Name ='ramesh' #name and Name are different
age = 21        # same  ,-5 yo ne tuple hunteyo integer : Whole numbers (no decimal)
height = 5.9   #  , -0.5 float : Numbers with decimals
is_student = True # boolean : Logical values (yes/no, 1/0)
hobbies = ["reading", "coding", "gaming"]  # list
person = {"name": "Bishal", "age": 21}     # dictionary 
tuple_example = (1, 2, 3)  # tuple
set_example = {1, 2, 3}    # set
z = 3 + 4j    #complex : Numbers with real and imaginary parts
value = None # NoneType : Represents “no value” or “nothing”

# Print the variables

print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is Student:", is_student)
print("Hobbies:", hobbies)
print("Person:", person)
print("Tuple Example:", tuple_example)
print("Set Example:", set_example) 
a, b, c = "apple", "banana", "cherry"
print("this", a,b,c)
print("Type",type(("apple", "banana", "cherry")))
print("Type",a)
print("tYPE",type(a))
# Print the types of the variables

print("Type of name:", type(name))
print("Type of age:", type(age))
print("Type of height:", type(height))
print("Type of is_student:", type(is_student))          
print("Type of hobbies:", type(hobbies))
print("Type of person:", type(person))
print("Type of tuple_example:", type(tuple_example))
print("Type of set_example:", type(set_example))

#Quotes "..." or '...' → Python treats it as a string. No quotes → Python treats it as a variable and looks up its value. Parentheses + commas → tuple

print("Type of name:" ,type("name")) 
# Perform basic operations

sum_age = age + 5
height_in_cm = height * 30.48  # convert height to cm
is_adult = age >= 18
hobbies.append("traveling")  # add a hobby  
person["city"] = "Kathmandu"  # add a new key-value pair to the dictionary
tuple_length = len(tuple_example)
set_example.add(4)  # add an element to the set
# Print the results of operations
print("Sum of age + 5:", sum_age)
print("Height in cm:", height_in_cm)
print("Is Adult:", is_adult)
print("Updated Hobbies:", hobbies)
print("Updated Person:", person)
print("Length of Tuple Example:", tuple_length)
print("Updated Set Example:", set_example)

# Demonstrate type casting

age_str = str(age)          # int to str
height_int = int(height)    # float to int
is_student_int = int(is_student)  # bool to int
hobbies_tuple = tuple(hobbies)    # list to tuple
person_items = list(person.items())  # dict to list of tuples

# Print the results of type casting

print("Age as String:", age_str)
print("Height as Integer:", height_int)
print("Is Student as Integer:", is_student_int)
print("Hobbies as Tuple:", hobbies_tuple)
print("Person Items as List:", person_items)

# Demonstrate type checking

print("Is 'name' a string?", isinstance(name, str)) # is the varaible name which value is 'bishal' a instance(object) of class string?
print("Is 'age' an integer?", isinstance(age, int))
print("Is 'height' a float?", isinstance(height, float))
print("Is 'is_student' a boolean?", isinstance(is_student, bool))
print("Is 'hobbies' a list?", isinstance(hobbies, list))
print("Is 'person' a dictionary?", isinstance(person, dict))
print("Is 'tuple_example' a tuple?", isinstance(tuple_example, tuple))
print("Is 'set_example' a set?", isinstance(set_example, set))


# Demonstrate variable reassignment
name = "Alex"
age = 25
height = 6.1
is_student = False
hobbies = ["painting", "cycling"]
person = {"name": "Alex", "age": 25}
tuple_example = (4, 5, 6)
set_example = {4, 5, 6}
# Print the reassigned variables
print("Reassigned Name:", name)
print("Reassigned Age:", age)
print("Reassigned Height:", height)
print("Reassigned Is Student:", is_student)         
print("Reassigned Hobbies:", hobbies)
print("Reassigned Person:", person)     
print("Reassigned Tuple Example:", tuple_example)
print("Reassigned Set Example:", set_example)       

# Demonstrate multiple assignments
x, y, z = 10, 20.5, "Hello"
print("x:", x)
print("y:", y)
print("z:", z)

# Demonstrate unpacking a list
hobby1, hobby2 = hobbies # cant be hobby3 as there are only 2 hobbies in the list
print("Hobby 1:", hobby1)
print("Hobby 2:", hobby2)
print("Hobby 3:", hobby2) # jasto unpack garda , hamle 3 wata hobby leyam ,hobby3 vane error aucha
# Demonstrate unpacking a dictionary
name_value, age_value = person.values()
print("Name Value:", name_value)
print("Age Value:", age_value)
# Demonstrate unpacking a tuple
a, b, c = tuple_example
print("a:", a)
print("b:", b)
print("c:", c)
# Demonstrate unpacking a set (note: order is not guaranteed)
set_list = list(set_example)
set_a, set_b, set_c = set_list
print("Set a:", set_a)
print("Set b:", set_b)
print("Set c:", set_c)

# Demonstrate global and local variables

global_var = "I am a global variable"
def my_function():
    local_var = "I am a local variable"
    print(local_var)
    print(global_var)  # Accessing global variable inside the function
my_function()
print(global_var)
# print(local_var)  # This would raise an error as local_var is not defined globally    
# Demonstrate constants (by convention, using uppercase variable names)
PI = 3.14159
GRAVITY = 9.81
SPEED_OF_LIGHT = 299792458  # in meters per second
print("PI:", PI)
print("Gravity:", GRAVITY)
print("Speed of Light:", SPEED_OF_LIGHT)
# Attempting to change a constant (not recommended)
# PI = 3.14  # This is discouraged but not enforced by Python
# print("Modified PI:", PI) 

# Demonstrate variable naming conventions
myVariable = "camelCase"
my_variable = "snake_case"
MyVariable = "PascalCase"
print("Camel Case Variable:", myVariable)
print("Snake Case Variable:", my_variable)
print("Pascal Case Variable:", MyVariable)
# Demonstrate deleting variables
temp_var = "I will be deleted"
print("Temp Variable before deletion:", temp_var)
del temp_var
# print("Temp Variable after deletion:", temp_var)  # This would raise an error as
# temp_var is deleted

# Demonstrate using variables in f-strings
greeting = f"Hello, my name is {name}, I am {age} years old and my height is {height} feet."
print(greeting) 
# Demonstrate using variables in formatted strings
formatted_string = "Hello, my name is {}, I am {} years old and my height is {:.1f} feet.".format(name, age, height)
print(formatted_string)
# Demonstrate using variables in concatenation
concatenated_string = "Hello, my name is " + name + ", I am " + str(age) + " years old and my height is " + str(height) + " feet."
print(concatenated_string)

# Demonstrate variable scope
var = "global variable"
def outer_function():
    var = "enclosing variable"
    def inner_function():
        var = "local variable"
        print("Inner Function:", var)
    inner_function()
    print("Outer Function:", var)
outer_function()
print("Global Scope:", var)
# Demonstrate mutable vs immutable types
immutable_var = (1, 2, 3)  # tuple (immutable)
mutable_var = [1, 2, 3]    # list (mutable)
# Attempting to change immutable variable
# immutable_var[0] = 10  # This would raise an error
# Changing mutable variable
mutable_var[0] = 10
print("Immutable Variable (Tuple):", immutable_var)
print("Mutable Variable (List):", mutable_var)
# Demonstrate variable annotations (type hints)
student_name: str = "Bishal"
student_age: int = 21
student_height: float = 5.9
print("Student Name:", student_name)
print("Student Age:", student_age)
print("Student Height:", student_height)
# Demonstrate using vars() to get the __dict__ of the current scope
current_scope_vars = vars()
print("Current Scope Variables:", current_scope_vars)
# Demonstrate using globals() to get the global symbol table
global_scope_vars = globals()
print("Global Scope Variables:", list(global_scope_vars.keys()))
# Demonstrate using locals() to get the local symbol table
def demo_locals():
    local_var1 = "local1"
    local_var2 = "local2"
    print("Local Scope Variables:", locals())
demo_locals()


# Demonstrate variable shadowing
var_name = "global var"
def shadowing_function():
    var_name = "local var"
    print("Inside Function:", var_name)
shadowing_function()
print("Outside Function:", var_name)
# Demonstrate using id() to get the memory address of a variable
var_id = 42
print("Value of var_id:", var_id)
print("Memory Address of var_id:", id(var_id))

# Demonstrate using the del statement to delete multiple variables
a = 10
b = 20
c = 30
print("Before deletion: a =", a, ", b =", b, ", c =", c)
del a, b, c
# print("After deletion: a =", a, ", b =", b, ", c =", c
# )  # This would raise an error as a, b, c are deleted

# Demonstrate using the underscore (_) as a variable name
_ = "This is a throwaway variable"
print("Underscore Variable:", _)
# Demonstrate using variables in list comprehensions
squared_numbers = [x**2 for x in range(5)]
print("Squared Numbers:", squared_numbers)

# Demonstrate using variables in generator expressions
squared_gen = (x**2 for x in range(5))
print("Squared Numbers from Generator:", list(squared_gen))

# Demonstrate using variables in lambda functions
add = lambda x, y: x + y
result = add(5, 10)
print("Result from Lambda Function (5 + 10):", result)
# Demonstrate using variables in exception handling
try:
    result = 10 / 0
except ZeroDivisionError as e:
    error_message = str(e)
    print("Caught an exception:", error_message)        

# Demonstrate using variables in loops  
for i in range(5):
    print("Loop iteration:", i)
# Demonstrate using variables in conditional statements
number = 10
if number > 0:
    print(number, "is a positive number.")
elif number == 0:
    print(number, "is zero.")
else:
    print(number, "is a negative number.")
# Demonstrate using variables in functions
def greet_user(username):
    return f"Hello, {username}!"
greeting_message = greet_user("Bishal")
print(greeting_message)

import sys

phonenumber = 19929
print(f"Value: {phonenumber}, Type: {type(phonenumber)}, Memory id: {id(phonenumber)}")
#type() tells the data type. id() tells the memory identifier.
print(sys.getsizeof(phonenumber)) # getsizeof() tells the size of variable in bytes


print("Is 'set_example' a object?", isinstance(set_example, object))