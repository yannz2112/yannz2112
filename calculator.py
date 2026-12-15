# SIMPLE CALCULATOR

# HOME PAGE
name = input('Before we start, what is your name? : ')
print('Welcome to Calculator V1.0.0 ' + name + '!')

# PROCESSING
number1 = input('Input first number: ')
number1_i = int(number1)
ask1 = input('Before we continue to second number, select the math addition. [1].Plus, [2].Negative, [3].Divided, [4].Times: ')
if ask1 == '1':
    print('You choose plus!')
    number2 = input('Input the second number: ')
    number2_i = int(number2)
    result = number1_i + number2_i
    print('the result is ' + str(result))
elif ask1 == '2':
    number2_2 = input('Input the second number: ')
    number2_2_i = int(number2_2)
    result2 = number1_i - number2_2_i
    print('The result is ' + str(result2))
elif ask1 == '3':
    number2_2_2 = input('Input the second number: ')
    number_2_2_2_i = int(number2_2_2)
    result3 = number1_i / number_2_2_2_i
    print('The result is ' + str(result3))
elif ask1 == '4':
    number2_2_2_2 = input('Input the second number: ')
    number2_2_2_2_i = int(number2_2_2_2)
    result4 = number1_i * number2_2_2_2_i
    print('The result is ' + str(result4))
