#tuple : 
# A tuple is a collection which is ordered and unchangeable. In Python tuples are written with round brackets.

a=(1,2,3,4,)
print(a)
print (type(a))

b=(1)
print(type(b))

C=(9,)
print(type(C))

R=("raheb", 7, True, 0.87, 4+2j)
print(R)
R.remove(7) #tuples are immutable we cant change the values
print(R)