from math import sqrt

options = ["Add", "Subtract", "Divide", "Multiply", "Squared", "Square Root", "Exit"]

def print_result(result):
    print(f"Result: {result}")

while True:
    print("Options:")
    for i, opt in enumerate(options):
        print(f"{i + 1}. {opt}")
    try:
        option = int(input("Enter option number: "))
        if option < 5:
            first_num = float(input("Enter first number: "))
            second_num = float(input("Enter second number: "))
            if option == 1:
                    print_result(first_num + second_num)
            elif option == 2:
                print_result(first_num - second_num)
            elif option == 3:
                print_result(first_num / second_num)
            elif option == 4:
                print_result(first_num * second_num)
        if option == 5:
            number = float(input("Enter a number: "))
            print_result(number * number)
        if option == 6:
            number = float(input("Enter a number: "))
            print_result(sqrt(number))
        if option == 7:
            break
    except ValueError:
        print("Please enter a number.")
    except KeyboardInterrupt:
        print("Program stopped by user.")
        break