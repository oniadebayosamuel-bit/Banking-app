number1 = float(input('Input first number: '))
number2 = float(input('input second number: '))
print('choose operation: +, -, *, /')
operation = input('choose your operation: ')
if operation == '+':
    print('Answer: ',number1 + number2)
elif operation == '*':
    print('Answer: ',number1 * number2)
elif operation == '-':
    print('Answer: ',number1 - number2)
elif operation == '/':
    print('Answer: ',number1 / number2)
else:
    print('Invalid Operation')