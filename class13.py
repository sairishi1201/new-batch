#22/6/2026
'''
Tuple sequence / Data sturucture:
1.it is a process of grouping individual entities into a single entity
2.insertion order is preserved
3.duplicates sre allowed
4.it is immutable
5.in order to perform oprations in tuple we have to do some operations to convert the list to tuple
6.tuple can be accesed by indexing
7.it supports to store similar and disimiar objects
8. it is represented by ().
'''
t=tuple()
print(type(t))
#example 2:
t=(12,11,13,14)
print(t)
#example 3:
t=(10,True,27,'python',15.2)
for ind in range(len(t)):
    print(t[ind])     #end=' '
#example 4:
a=77
b=13
c=33
d=22
t=a,b,c,d
print(t)
#unpacking
x,y,z,n=t
print(x,y,z,n)
'''
        list                                   tuple
1.it is represted by []                    1.it is represented by ()
2.it is mutable                            2.it is mutable
3.support to perform operations directly   3.supports to perform operations indirectly



set sequence  / data structure
1.it is a process of grouping individual objects into single entity of unoque objects
2.insertion is not preserved
3.duplicates are not allowed
4.it is mutable
5.it is reprsented by {} atleast one obj in it
6. it will support similar and disimar things.
7. it will not allow to index and slice tuple objects.
 
'''