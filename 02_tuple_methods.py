r=("raheb", 7, True, 0.87, 4+2j)
print(r.count("raheb"))
index= r.index(True,0)  #(value, start, end)
# searches the tuple for a specified value and returns the position of where it was found
print("thats",index) 


#commom operations
a=(1,2,3,4,5,6,7,8,9)
length=len(a)
print(length)

slicing=a[1:3] #slicing
print(slicing) 

#concatenation
b=(6,3,8,1,76,77)
sum=(a+b)
print(sum)

#repeatation
repeat=a*7 #repeat the tuple for 7 times
print(repeat) 

#memebership : it returns true if the value is found in the tuple
print(9 in a)
print(456 in a)

#iteration it iterates through each item in the tuple
t=("raheb", 7, True, 0.87, 4+2j)
for items in t:
    print(items)

#packing and unpacking
#packing
# packing is the process of assigning multiple values to a single variable
fruits=("apple", "banana", "cherry")
print(fruits)
#unpacking
(green, yellow, red)=fruits
print(green)
print(yellow)
print(red)
print("i like", red)  

