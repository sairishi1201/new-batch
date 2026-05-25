#22/5/26
#int (data type)

#1. It reserves memory of 28 bytes.
#2. It stores object (value/data) with -ve, +ve and 0.
#3. In Python 2 version long data type was separately provided later in Python 3 it is removed.
#4. In Python 3 int data type itself will store long values as well.
#5. For Integer Interning - CPython - Automatically interns a specific range of integers from -5 to 256.
#6. If object is more than 256 then python does not provide sharing of object.
#7. The max object size in python is 2^63-1. If object is with this max value then mathematical operations can be performed very fast.
#8. If object exceeds 2^63-1 then python internally provides number in the form of array, where mathematical operations are performed slow and degrades performance.

#Example 1:

a=33
b=44
c=82
print(type(a))
a.__class__
import sys
sys.getsizeof(a)
sys.maxsize
print(type(b))
print(type(c))
print(a)
print(b)
print(c)

#9. From Python 3.6, an integer object can be included with underscore as separator of digits.
#10. Multiple underscores can be provided separating by digits.
#11. Two or more underscores next to each other is not allowed.

#Example 2:

x=12_899_5			
y=1_2_89_95			
print(x, y)			

#12. Integer object in python can be represented in following forms;
#	a. Decimal form
#	b. Binary form
##	d. Hexa decimal form

  #  Note: Even though object is represented in the form of above listed forms still
	#  PVM (Python Virtual Machine) always returns result as integer.

#Decimal form (base-10)

#1. It is a default number system.
#2. It will allow to store digits between 0 to 9.

#Example 3:

a=83715
type(a)
print(a)

#Binary form (base-2)

#1. It will allow to store 0s and 1s.
#2. It is represented by 0b (or) 0B.

#Example 4:

x=0b1111
type(x)
print(x)
15
y=0B1010
type(y)
print(y)
 

#Octal form (base-8)

#1. It will allow to store digits from 0 to 7.
#2. It is represented by 0o (or) 0O

#Example 5:

x=0o123
type(x)
print(x)

#Hexa Decimal Form (base-16)

#1. It will allow to store digits from 0 to 15 of which 0 to 9 will be digits and 10 to 15 will be thru alphabets - a to f / A to F
#2. It is represented by 0x (or) 0X

#Example 6:

x=0x123
type(x)

print(x)
y=0x12f
type(y)
print(y)
z=0xFACE
type(z)
print(z)

#Note:
i=0b10
j=0o10
k=0x10
print(i, j, k)
res=0b10*0o10+0x10
print(res)
32

#Base conversions using functions bin(), oct(), hex()

#bin()	converts decimal, octal and hexa decimal value to binary value.

bin(65)
bin(15)
bin(0o12)
bin(0x12)

#oct()	converts decimal, binary and hexa decimal value to octal value.
oct(10)
oct(128)		
oct(0b1111)		
oct(0x12)		


#hex()	converts decimal, binary and octal value to hexa decimal value.

hex(100)
hex(0b111111)
hex(0o123)
