#5/6/2026
# Simple GST Billing Program

code = input("Enter product code: ")
name = input("Enter product name: ")
qty = int(input("Enter quantity: "))
price = float(input("Enter price: "))

amount = qty * price

if amount >= 5000:
    gst = amount * 0.18
elif amount >= 3000:
    gst = amount * 0.14
else:
    gst = amount * 0.08

net = amount + gst

print("Amount =", amount)
print("GST =", gst)
print("Net Bill =", net)
# Simple Electricity Bill Program

cid = input("Enter Consumer ID: ")
prev = int(input("Enter Previous Reading: "))
curr = int(input("Enter Current Reading: "))

units = curr - prev

if units >= 500:
    bill = units * 1.25
else:
    if units >= 300:
        bill = units * 1.00
    else:
        if units >= 100:
            bill = units * 0.80
        else:
            bill = units * 0.50

print("Consumer ID =", cid)
print("Units Consumed =", units)
print("Bill Amount =", bill)

#6/6/2026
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



#write a program to input n value.display 1st n prime numbers?
start=int(input("enter n value"))
end=0
num=2
while end<start:
    x=2
    while x<num:
        if num%x==0:
            break
        x=x+1
    if num==x:
        print(num)
        end=end+1
    num=num+1
'''Q1.write a program to create empty list for nested list.input no of rows and number of columns
#for nested list.create empty list to store objects in to it for columns and then
add that list to nested list.find the matrix by checking the validation.'''

