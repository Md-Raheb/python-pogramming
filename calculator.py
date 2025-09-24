print ("calculator")
enter_number1 = int(input("enter_number"))

number1=float(enter_number1)
enter_number2=int(input("enter_number"))
number2=float(enter_number2)

oper=input("choose operation : [+,-,*,/]")
if oper == "+" :
    print (enter_number1+enter_number2)
elif oper == "-" :
    print (enter_number1-enter_number2)
elif oper == "*" :
    print (enter_number1*enter_number2) 
elif oper == "/" :
    print (enter_number1/enter_number2)
else:
     print("Something went wrong. Invalid operator.")
    