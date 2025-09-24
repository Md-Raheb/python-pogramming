# List methods in python
#1 append() - adds an element at the end of the list
friends= ["raheb", 7, True, 0.87, 4+2j]
friends.append("messi")
print(friends)

#2 sort() - sorts the list in ascending order

Numbers=[1,9,7,4,6,8,3,0,5,2,10]
Numbers.sort()
print(Numbers)

#3 reverse() - reverses the order of the list
Numbers.reverse()
print(Numbers)

#4 insert() - inserts an element at a specified position

l1=[0,5,7,17,4,1]
l1.insert(2,10) # 2 is the index position and 10 is the value to be inserted
print(l1)   

l2=[12,45,78,32,14]
l2.pop(2) # removes the element at the specified position
print(l2)

value=l2.pop(3) # removes the element at the specified position and returns the value
print(value)
print(l2)

l3=[23,45,67,89,12]
l3.remove(67) # removes the first occurrence of the specified value
print(l3) 

#coping  lists 
l4=[1,2,3,4,5] 
l5=l4.copy() # copies the list
print(l5)



