# Working with the format() method, f-strings, & escape sequences
name = "bishal"
age = 22
height = 1.75
is_student = True
# Using the format() method
print("Hello {}, you are {} years old.".format(name, age))
print("Your height is {:.2f} meters.".format(height))
print("Is Student: {}".format(is_student))
# Using f-strings (Python 3.6+)
print(f"Hello {name}, you are {age} years old.")
print(f"Your height is {height:.2f} meters.")
print(f"Is Student: {is_student}")
# Using escape sequences
print("Hello\t{name},\nyou are {age} years old.".format(name=name, age=age))
print("Your height is {height:.2f} meters.\nIs Student: {is_student}".format(height=height, is_student=is_student))


# Example 1 — Positional formatting

name = "Bishal"
age = 20
print("My name is {} and I am {} years old.".format(name, age))

# Example 2 — Indexed formatting
print("My name is {0} and I am {1} years old. {0} is learning Python.".format(name, age))

print("{1} is learning {0}".format("Python", "Bishal"))

# Example 3 — Named placeholders
print("My name is {name} and I am {age} years old.".format(name=name, age=age))
print("My name is {n} and I am from {c}".format(n="Bishal", c="Nepal"))

# Example 4 — Formatting numbers
pi = 3.14159265
print("Value of pi: {:.2f}".format(pi))  # 2 decimal places
number = 1000
print("Formatted number: {:,}".format(number))  # with comma as thousand separator

# Example 5 — f-strings (Python 3.6+)
print(f"My name is {name} and I am {age} years old.")
print(f"Value of pi: {pi:.2f}")  # 2 decimal places
print(f"Formatted number: {number:,}")  # with comma as thousand separator
# Example 6 — Escape sequences
print("Hello\t{name},\nyou are {age} years old.".format(name=name, age=age)) #\t is tab(indentation). \n is new line
print("This is a backslash: \\") 
print("He said, \"Python is awesome!\"")
print('It\'s a beautiful day!')     
print("It's a beautiful day!")

