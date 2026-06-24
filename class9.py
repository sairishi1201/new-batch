#6/6/2026
#iterative statements
'''
python supports with the following loops
1.for loop
2.while loop
'''
#while loop
#example 4
#write a program

#example 5 
#write a program to input n value. display factors of that number?
n=int(input("enter n value"))
x=1

while x<n:
    if n%x==0:
        print("%d * %d =%d"%(x,n//x,n))
    x=x+1
#example 6
#write a program to input n value.check wheather a given number is perfest number or not?
#perfect num-sum of factors of a given number excluding itself should be equal to resultant number.
n=int(input("enter n value"))
x=1
s=0
while x<n:
    if n%x==0:
        s=s+x
    x=x+1
if n==s:
    print("it is perfect number")
else:
    print("it is not perfect number")
#example 7
#write a program to display sum of n natural numbers
n=int(input("enter n value"))
x=1
s=0
while x<=n:      #n*(n+1)/2
    print(x,end=' ')
    s=s+x
    x=x+1
print("\nsum of%d natural number is %d"%(n,s))

#example 8:write a program wheather it is prime number ir not
n=int(input("enter n value"))
x=2
while x<n:
    if n%x==0:
        print("It is not a prime number")
        break
    x=x+1
if n==x:
    print("It is a prime number")

#break:
'''
1.it is a key word
2.it terminates the loop
3. after terminating loop,statements after loop gets executed'''

#example 9
#write a program to input start and end values.display the the prime numbers with in range.
start=int(input("enter starting value"))
end=int(input("enter ending value"))
while start<=end:
    x=2
    while x<start:
        if start%x==0:
            print("It is not a prime number")
            break
        x=x+1
    if start==x:
        print("It is a prime number")
    start=start+1
#example 10
#write a program to input start and end values.display the the prime numbers inthe range ending with 3?
start=int(input("enter starting value"))
end=int(input("enter ending value"))
while start<=end:
    if start%10==3:
        x=2
        while x<start:
            if start%x==0:
                break
            x=x+1
        if start==x:
            print("It is a prime number ending with 3: %d" % start)
    start=start+1
