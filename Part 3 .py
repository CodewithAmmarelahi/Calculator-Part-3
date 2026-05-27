import math

while True:

    print("\n    Python Calculator Part 3    ")

    ask = input("Choose option (power / sqrt / simple): ").lower()

    if ask == 'power':

        A = float(input("Enter first number: "))
        B = float(input("Enter second number: "))

        print("Answer =", A**B)

    elif ask == 'sqrt':

        A = float(input("Enter number: "))

        if A < 0:
            print("Invalid Number")

        else:
            print("Square Root =", math.sqrt(A))

    elif ask == 'simple':

        A = float(input("Enter first number: "))
        B = float(input("Enter second number: "))

        C = input("Enter your operation(+,-,*,/):")
        if C == '+':
            print(A+B)
        elif C == '-':
            print(A-B)
        elif C == '*':
            print(A*B)
        elif C == '/':
            if B == 0:
                print('Cannot divide by zero')
            else:
                print(A/B)
        else :
            print("Something Went wrong...")
    else :
        print('Please choose a valid option....')
    cont = input('\n Do you want to continue? (Yes/No:) ').lower
    if cont == 'no':
        print('Exiting from calculator.....')
        break