def odd_even_checker():
    # Using while loop to continuously prompt user for input
    while True:
        # Prompt user for a number
        try:
            number = int(input("Enter a number: "))
            print(number)
        except ValueError:
            print("invalid number")
            continue
# Check if the number is even or odd
        if number % 2 == 0:
            print("The number is even")
        else:
            print("The number is odd")


         
        choice = input("check another number? (yes/no): ").lower()

        if choice != "yes":
            print("Goodbye!")
            break

odd_even_checker()