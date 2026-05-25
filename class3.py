#20/5/2026
#variables

#Variables are classified into 2 types;
#	a. Application variables - which are used in programming
#	b. Environment variables - which are created at OS.
#			SET - to create environment variable with value.
#ECHO - to display value of a variable.
#		These variables can be created for temporary and can also be created for permanent.
#		Variables created in OS are case insensitive.

#Python variables

#1. Variable is a label for a location in memory.
#2. In Python, variables do not store data directly instead, they act as references (pointers) to objects/data/value created in memory.
#3. Variables dont require declaration.
#4. In Python memory is divided into 2 regions;
#	a. Stack Memory
#	b. Heap Memory
	
#	a. Stack Memory
#	   This stores function calls and references (the variable names themselves).
#   When we call a function, a new "stack" is created to hold its local variables.
#	   It is managed automatically by the Python interpreter.
#	   It works in LIFO (Last In First Out).
#	b. Heap Memory
#	   Memory used for dynamic memory allocation.
#	   All objects (integers, strings, lists, tuples,.... etc.) and data structures 	   are stored in this memory. 
#	   This is managed by Python Memory Manager thru reference count and garbage collection.
#	   Memory will be freed when objects reference count becomes zero.
		
#	Stack and Heap memory 	-	refer to .png file
#	Example of stack and heap memory for integer object - refer to .png file

#5. object has a type not the variable. A variable can hold objects of different types whenever required.
#6. Interning in Python
#	Interning is a memory optimization technique in Python where interpreter keeps a single shared object for certain values instead of creating multiple identical objects, which saves memory and can improve performance.
#	Example : For Integer Interning - CPython - Automatically interns a specific range of integers from -5 to 256.

