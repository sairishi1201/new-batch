#10/6/2026
#nested for loop
for i in range(1,4):
    for j in range(1,4):
        if i!=j:
            print('i=',i,'j=',j)
#example 5
for i in range(1,4):
    for j in range(1,4):
        if i==j:
            break
            print('i=',i,'j=',j,'\n')
#example 6
for i in range(1,4):
    for j in range(1,4):
        if i!=j:
            break
    print('i=',i,'j=',j,'\n')
#example 7
for i in range(1,4):
    for j in range(1,4):
        if i!=j:
            continue
            print('i=',i,'j=',j,end=' ')
                     

##          **patterns**
#pattern  1:                        
                                   #mathematical exp
for i in range(1,6):               #for i in range(1,6):
    for j in range(1,i+1):         #x=x*10+i  
        print(j,end='')            #print(x)
    print()        

#pattern  2:
for i in range(1,6):        
        print(i,end='')            












#pattern 4:
for i in range(5,0,-1):             
    for j in range(1,i+1):           
        print(j,end='')            
    print()     

#pattern 5:








#pattern 6:floyds triangle
k=1
for i in range(1,5):             
    for j in range(1,i+1):           
        print(k,end=' ')    
        k=k+1        
    print()     

#pattern 7:slides triangle
for i in range(5,0,-1):             
    for j in range(i,6):           
        print(j%2,end='')    
    print()     

#11/6/26
#pattern 8:

for i in range(1,7):
    for j in range (i,6):
        print(j,end='')
    for k in range(1,i):
        print(k,end='')
    print()

#pattern 9:
for i in range(1,6):
    print(' '*(i-1),end='')
    for j in range (i,6):
        print(j,end='')
    print()

#pattern 10:
for i in range(1,6):
    print(end=' '*(5-i))
    for j in range (1,2*i):
        print('*',end='')
    print()

#pattern 11:
for i in range(1,6):
    print(end=' '*(5-i))
    for j in range (1,i):
        print(j,end='')
    for k in range(i,0,-1):
        print(k,end='')
    print('\n')
    
#pattern 12:
for i in range(5,0,-1):
    print(end=' '*(5-i))
    for j in range (1,i):
        print(j,end='')
    for k in range(i,0,-1):
        print(k,end='')
    print()