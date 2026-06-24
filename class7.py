#4/6/2026
n=int(input('enter n value'))
if n==10:
    print("value is equal to n")
#if else
#example 1
n=int(input('enter n value'))
if n==10:
    print("value is equal to n")
else:
    print("value is not equal to n")
print("byee")
#example 2
n=int(input('enter n value'))
if n%2==0:
    print("it is even")
else:
    print("it is odd")
#example 3
x=int(input('enter n value'))
if x*2==n:
    print("it is even")
else:
    print("it is odd")
#xample 4
import math
n=int(input('enter n value'))
x=int(math.sqrt(n))
if x*x==n:
    print("it is perfect square")
else:
    print("it is not perfect square")
#xample 5
import calendar as c
yr=int(input("enter year:"))           
 #if(yr%4==0andyr%100!=0)oryr%400==0 another logic
if c.isleap(yr):
    print(f"{yr} is leap year")
else:
    print(f"{yr} is not 11 leap year")