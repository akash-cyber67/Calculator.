def sum(num1,num2):
    return num1+num2

# sub of two number
def sub(num1,num2):
    # if num1>num2:
    #     return num1-num2
    # else:
        return num2-num1

def multiply(num1,num2):
    return num1*num2

def division(num1,num2):
    return num1/num2

def avg(num1,num2):
    return (num1+num2)/2

print("Please select an operation from provided option\n" \
"1.Addition\n" \
"2.Subtract\n" \
"3.Multiplication\n" \
"4.Division\n" \
"5.Average\n")   


select = int(input("choose option from 1 to 5: "))
num1 =int(input("enter your number here:"))
num2 = int(input("enter your number: "))

# print the result
if (select==1):
    print(f"{num1} + {num2}  = {sum(num1,num2)}")
elif (select==2):
    print(f"{num1} - {num2}  = {sub(num1,num2)}")
elif (select==3):
    print(f"{num1} x {num2}  = {multiply(num1,num2)}")
elif (select==4):
    print(f"{num1}/{num2}  = {division(num1,num2)}")
elif (select==5):
    print(f"({num1}+{num2})/2  = {avg(num1,num2)}")  
else:
    print("Choosen Invalid operation,Please try again!")  
