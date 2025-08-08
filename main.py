from math import sqrt

options = ["Add", "Subtract", "Divide", "Multiply", "Squared", "Square Root", "Exit"]

def print_message(message, color=31):
    print(f"\033[{color};1m\n{message}\033[0m\n")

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
                print_message(f"Result: {first_num + second_num}", 32)
            elif option == 2:
                print_message(f"Result: {first_num - second_num}", 32)
            elif option == 3:
                print_message(f"Result: {first_num / second_num}", 32)
            elif option == 4:
                print_message(f"Result: {first_num * second_num}", 32)
        if option == 5:
            number = float(input("Enter a number: "))
            print_message(f"Result: {number * number}", 32)
        if option == 6:
            number = float(input("Enter a number: "))
            print_message(f"Result: {sqrt(number)}", 32)
        if option == 7:
            break
    except ValueError:
        print_message("Please enter a number.")
    except KeyboardInterrupt:
        print_message("\nProgram stopped by user.")
        break