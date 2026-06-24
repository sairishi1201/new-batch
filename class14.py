'''
23/06/2026
1.issubset()
2.issuperset()

frozen set sequence:
1.it is simialr to set sequence but it is immutable and set i mutable
2.set will support to perform manipulation over objects but frozen set will not
3.frozen set will perform like union,intersection,difference and symmetric difference operations
4. it is represented as frozenset()'''
s1={12,13,14,15,16}
fs=frozenset(s1)
print(type(fs))
print(fs)
'''
bytes sequence:
1. tis sequence will create objects as members of array.
2.byte objects should be in the range of 0 to 255.if the range exceeds it shows value error.
3.it is immutable
4.byte sequence cant be accesed directly it cam be accesed through index positions.
5.5. it is created using tuple, list ,string,set.....etc
6. when bytes sequence is created using string then it should be preceeded by b.'''
#example 1:
lst=[12,13,14,15,16]
b=bytes(lst)
print(b)          #b'\x0c\r\x0e\x0f\x10 --->it shows the path we cant acces directly
print(b[1])
#example 2:
s='computer'
b=s.encode('utf-8')          #correct in Python 3: encode string to bytes



s=b'computer'
b=bytes(s)
for ind in range(len(b)):
    print(chr(b[ind]),end=' ')

#example 3:
n=7
b=bytes(n)
len(b)
for ind in range(len(b)):
    print(b[ind],end=' ')


'''
bytearray sequence:
1.it is similar to bytes being differed at one point i.e bytes is immutable and bytearray is mutable.
2.byte objects should be in the range of 0 to 255.if the range exceeds it shows value error.
3.it is immutable
4.byte sequence cant be accesed directly it cam be accesed through index positions.
5. it is created using tuple, list ,string,set.....etc
6. when bytearray sequence is created using string then it should be preceeded by b.'''
#example 1:
lst=[12,13,14,15,16]
ba=bytearray(lst)
for ind in range(len(ba)):
    print(ba[ind],end=' ')

ba[1]=77
for ind in range(len(ba)):
    print(ba[ind],end=' ')


s=b'hyd'
ba=bytearray(s)
for ind in range(len(ba)):
    print(chr(ba[ind]))


'''
Dictionary Data Structure:
1.it represents data structure in a different way compared to list,tuple,set.
2.it represents the data in the form of key,value pairs.
3.it is mutable.
4.it is represented by {}.
7.key and values can be similar and disimilar things.
8.no indexing and no slicing

'''
#example 1:
d={}
print(type(d))            
d=dict()
print(d)
#example 2:
d={1:'python',2:'java',3:'c++'}
print(d)
#example 3: ket can be duplicated but words can be duplicated
d={1:'python',2:'java',3:'c++',2:'python'}
print(d)