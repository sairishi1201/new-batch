#18/6/2026
























#example 5:accesing a list using index positions
lst=[10,'sai',True,'rishi',11,False]
#method 1 -using while loop
n=len(lst)
i=0
while i<n:
    print(lst[i])
    i+=1
#method 2 -using for loop
for i in range(n):
    print(lst[i],end=' ')
print()
#method 3-accesing objects
for obj in lst:
    print(obj,end=' ')
print()
#method-4 accesing list using +ve index positions
for ind in range (n-1,-1,-1):
    print(lst[ind],end=' ')
print()
#method-5 accesing list using -ve index positions
for ind in range (-1,-n-1,-1):
    print(lst[ind],end=' ')
print()
#method-6:accaccesing list using +ve and -ve index positions
for ind in range(n):
    print(lst[ind],'+ve index position:',ind,'-ve index position:',ind-n)
