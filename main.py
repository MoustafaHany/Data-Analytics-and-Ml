num1 = eval(input("Enter The First Number : "))
num2 = eval(input("Enter The Second Number : "))
opertion=input('Enter Your Operation : ')
if opertion=='+':
    print(f'{num1} {opertion} {num2} = {num1+num2}')
elif opertion=='-':
    print(f'{num1} {opertion} {num2} = {num1-num2}')
elif opertion=='*':
    print(f'{num1} {opertion} {num2} = {num1*num2}')
elif opertion=='/':
    print(f'{num1} {opertion} {num2} = {num1/num2}')
else:
    print('Invalid Input')

