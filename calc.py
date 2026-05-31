# آلة حاسبة بسيطة

while True:
    # Input first number
    while True:
        try:
            first_number = float(input('Enter first number: '))
            break
        except ValueError:
            print('Invalid input. Please enter a number')

    # Input operation type
    while True:
        try:
            operation = input('Enter operation (+, -, *, /): ')
            if operation in ('+', '-', '*', '/'):
                break
            else:
                raise ValueError
        except ValueError:
            print('Invalid operation. Choose +, -, *, /')

    # Input second number
    while True:
        try:
            second_number = float(input('Enter second number: '))
            if operation == '/' and second_number == 0:
                print('Cannot divide by zero. Try again')
                continue
            break
        except ValueError:
            print('Invalid input. Please enter a number')

    # Print result
    if operation == '*':
        print('Result:', first_number * second_number)
    elif operation == '/':
        print('Result:', first_number / second_number)
    elif operation == '-':
        print('Result:', first_number - second_number)
    elif operation == '+':
        print('Result:', first_number + second_number)

    # Ask to repeat
    repeat = input('Do you want another calculation? (y/n): ')
    if repeat.lower() == 'n':
        print('Goodbye!')
        break
