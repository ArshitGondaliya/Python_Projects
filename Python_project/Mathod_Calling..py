import Calculation as cal

no1 = input("Enter first number: ")
no2 = input("Enter Second number: ")

num1 = cal.get_Num(no1)
num2 = cal.get_Num(no2)

A = cal.Add(num1, num2)
S = cal.sub(num1, num2)
M = cal.Mul(num1, num2)
D = cal.Div(num1, num2)

print(A)
print(S)
print(M)
print(D)