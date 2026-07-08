# Simple Program

def get_Num(n0):

    if "." in n0:
        num = float(n0)
    else:
        num = int(n0)
    return num

def Add(no1, no2):
    add=no1+no2
    return add

def sub(no1, no2):
    sub=no1-no2
    return sub

def Mul(no1, no2):
    mul=no1*no2
    return mul

def Div(no1, no2):
    div=no1/no2
    return div

no1 = input("Enter first number: ")
no2 = input("Enter Second number: ")

num1 = get_Num(no1)
num2 = get_Num(no2)

A = Add(num1, num2)
S = sub(num1, num2)
M = Mul(num1, num2)
D = Div(num1, num2)

print(A)
print(S)
print(M)
print(D)