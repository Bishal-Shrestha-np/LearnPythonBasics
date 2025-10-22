# Basic Arithmetic Operations

a = 10
b = 3

print(a + b)   # 13 Addition
print(a - b)   # 7 Subtraction
print(a * b)   # 30 Multiplication
print(a / b)   # 3.333... Division
print(a // b)  # 3 Floor Division (integer division)
print(a % b)   # 1 Modulus (Remainder)
print(a ** b,"\n")  # 1000 Exponentiation (Power)
print("-" * 20)

""" 
Operator Precedence (Order of Execution)
When multiple operators are used in one expression, precedence determines which is done first.

Precedence	   Operator	      Example	    Result
1️	         () Parentheses	   (2 + 3) * 4	  20
2️        	 ** Exponent	   2 ** 3 * 4	  32
3️	         *, /, //, %	   10 + 6 / 3	 12.0
4️	         +, -	           10 - 2 + 3	 11
 
"""


# Combined Assignment Operators

a = 5
print(a)
a += 3  # 8
print(a)
a -= 2  # 6
print(a)
a *= 2  # 16
print(a)
a/=2
print(a)
a//=2
print(a)
a%=2
print(a)
a**=2
print(a,"\n")
print("-" * 20)


# Area of Rectangle

length = int(input("Enter the length of rectangle: "))
breadth = int(input("Enter the breadth of rectangle: "))
area = length* breadth
print(f"Area of rectangle (l*b) is {area}")
print("-" * 20)

