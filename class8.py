#5/6/2026
import calendar
print(calendar.calendar(2026))
cd=int(input("enter current day"))
cm=int(input("enter current month"))
cy=int(input("enter current year"))
bd=int(input("enter birth day"))
bm=int(input("enter birth month"))
by=int(input("enter birth year"))
if cd<bd:
    cd=cd+30
    cm+cm-1
if cm<bm:
    cm=cm+12
    cy+cy-1
rd=cd-bd
rm=cm-bm
ry=cy-by
print("age of thr person is")
print(f"years ={ry} months={rm} days= {rd}")


a=int(input("enter a value: "))
b=int(input("enter a value: "))
c=int(input("enter a value: "))
if a==b==c:
    print("all are equal")
else:
    if a>b and a>c:
        print("a is bigger" )
    else:
        if b>c:
            print("b is bigger")
        else:
            print("c is bigger")

#nested if conditional statement
'''syntax:
if condition:
      statements
        if condition:
            statements
            else:
                statements
else:
    statememts'''
n=int(input("enter n value :"))
if n>0:
    print("it is positive")
    if n%2==0:
        print("it is even")
    else:
        print("it is odd")
else:
    print("it is neagitive")

#match case statement
'''
1.it is a process of grouping statements in the form of case blocks 
and execute them based on our choices
2.a case choice can be integer,float,string
3.when no choice get match then default block is executed and it shoould 
be always at last.
4.default block is optional
5.multiple choices to case block can be provided saperating by
syntax:
match variable:
case integer/float/string:
        statements
case integer/float/string:
        statements
case integer/float/string:
        statements
case_default:
        statements
'''
n=int(input("enter n value :"))
match n:
    case 1:
        print("you entered 1")
    case 1:
        print("you entered 2")
    case _default:
        print("invalid choice")
#example 2
n=float(input("enter n value :"))
match n:
    case 1.3:
        print("you entered 1.3")
    case 1.2:
        print("you entered 1.2")
    case _default:
        print("invalid choice")
#example 3
n=("enter text:")
match n:
    case "add":
        print("you entered add")
    case "mul":
        print("you entered mul ")
    case _default:
        print("invalid choice")
#example 4
w=input("Enter day name")
match w:
    case 'Mon'|'Tue'|'Wed'|'Thu'|'Fri':
        print("it is week day")
    case 'sat'|'sun':
        print('It is week end')
    case _default:
        print('Invalid day')
