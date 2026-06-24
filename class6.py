#23/5/26
#float data type

#1. It reserves a memory of 24 bytes.
#2. It does not perform interning (sharing object).
#3. In order to provide big value using small memory then value can be represented in exponential format.
#4. In order to know min and max value which can be provided for float type;
#	sys module provides a variable called float_info
#	float_info variable contains 2 sub variables - min, max

import sys

# Example 1:
a = 12.25
b = 12.25
print("a:", a)
print("b:", b)
print("a is b:", a is b)
print("type(a):", type(a))
print("sys.getsizeof(a):", sys.getsizeof(a))
print("sys.float_info.min:", sys.float_info.min)
print("sys.float_info.max:", sys.float_info.max)

# Example 2:
x = 1.2e3
print("x:", x)
print("type(x):", type(x))

#bool data type

#1. It reserves memory of 28 bytes.
##2. It supports to store boolean value True/False.
#3. Internally boolean value is represented in the form of integer. Hence reserved with a memory of 28 bytes.
#4. Standard notation for True is 1 and False is 0.

# Example:
x = True
y = True
z = False
print("x:", x, type(x), id(x))
print("y:", y, type(y), id(y))
print("x is y:", x is y)
print("sys.getsizeof(x):", sys.getsizeof(x))
print("x + y:", x + y)
print("x - y:", x - y)
print("x + z:", x + z)
print("x - z:", x - z)
print("z - x:", z - x)

#str data type

#1. It reserves memory of 49 bytes.
#2. string is defined as collection of characters, which includes alphabets, digits, spaces and special characters.
#3. string in python can be represented with double quotes / single quotes.
#4. string in python is case sensitive.
#5. string in python with no spaces provides interning (sharing object).

# Example 1:
s1 = "shareef"
s2 = "shareef"
print("s1 is s2:", s1 is s2)
print("s1, s2:", s1, s2)

#6. string in python with spaces does not provide interning (no sharing object).
#   It creates multiple strings which has same characters.

# Example 2: no interning to string
s3 = "ahmed shareef"
s4 = "ahmed shareef"
print("s3 is s4:", s3 is s4)
print("s3, s4:", s3, s4)

#7. string with spaces can also be interned (sharing object) using intern() of sys module
s4 = sys.intern(s3)
print("s4 interned is same as s3:", s4 is s3)
