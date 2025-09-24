# Arthematic operation

a=10
b=3
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a%b)
print(a**b)

#comparison or relational operator
x=5
y=10
print(x==y)
print(x!=y)
print(x>y)
print(x<y)
print(x>=y)
print(x<=y)

#logical operator  # and , or , not
# and operator : both the conditions should be true to get true
p=5
q=10
print(p>3 and q>5)
print(p>3 and q<5)
print(p<3 and q>5)
print(p<3 and q<5)

# or operator : any one condition should be true to get true
a=7
b=2
print(a>5 or b>5)
print(a>5 or b<5)
print(a<5 or b>5)
print(a<5 or b<5)

# not operator : it is used to reverse the result
x=8
y=4
print(not(x>5 and y>5))
print(not(x>5 or y>5))
print(not(x<5 and y<5))
print(not(x<5 or y<5))
 

#  Assignment operator : 

a1= 30
a1 +=5
print(a1)
a1-=20
print(a1)
a1*=3
print(a1)
a1/=5
print(a1)
a1//=2
print(a1)
a1%=3
print(a1)
a1**=3
print(a1)

# bitwise operator : & , | , ^ , ~ , << , >>
# & (AND) operator : it gives 1 if both bits are 1 otherwise it gives 0
x1=5  #  0101
y1=3  #  0011
print(x1 & y1)  # 0001 = 1
print(x1 | y1)  # 0111 = 7
print(x1 ^ y1)  # 0110 = 6
print(~x1)      # 1010 = -6
print(x1 << 2)  # 0101 00 = 20
print(x1 >> 2)  # 0001 = 1
