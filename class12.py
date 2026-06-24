#Nested lists
'''
1.A list which is created with in the '''














#acc essing rows from nested lists
lst=[[1,2,3],[4,5,6],[7,8,9]]
for r in range (len(lst)):
    print(lst[r])


#accesing individual objects of nested list
for r in range(len(lst)):
    for c in range(len(lst[r])):
        print(lst[r][c],end=' ')
    print()


    #working with shallow copy and deep copy using copy module
'''
1. copy module need to be imported
2. cpoy module provides following functions:
'''
