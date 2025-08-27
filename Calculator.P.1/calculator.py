# Command-line calculator implementing addition, subtraction, multiplication, and division.
# Uses float inputs to support decimals, validates inputs, and preserves precision.
# Designed to meet task requirements with comments explaining purpose and rationale.
# Defining the operators you will use for calculator.
# + - * // 
def subtract(a,b):  # Subtracts b from a and returns the result as a float.
    return a-b
def multiply(a,b):  # Multiply the two numbers and returns the result as a float.
    return a*b
def divide(a,b):    # Divide a by b and returns the result as a float.
    if b == 0:      # this is for validating the value of 0
        return "Error : Divisin By Zeros Is not Allowed"
    return a//b
def add(a,b):       # Adds two numbers and returns the result as a float.
    return a+b

# Validate the numeric input for the numbers

def get_numeric(value):
    """Prompts for a numeric input and returns it as a float.
    Why: Float supports both integers and decimals; retry ensures robust input validation."""
    while True:
        try:
            return float(input(value))
        except ValueError:
            print("You must enter a numeric value...")

# Define each input through variables to be used by user.
# Main calculator loop for repeated calculations
while True:
    # Get two valid numeric inputs
    a = get_numeric("Put the 1st number: ")
    b = get_numeric("Put the 2nd number: ")

    while True:   # This Loop for validate Operation Input to improve UX
        o = input("Insert Your Operation (+,-,/,*): ")
        if o in ["+","-","/","*"]:
            break
        print("Error: Input must be one of these operations '+,-,*,/'")

    # Perform the selected operation and display result
    result = None
    if o == "+":
        result = add(a,b)
    elif o == "-":
        result = subtract(a,b)
    elif o == "/":
        result = divide(a,b)
    elif o == "*":
        result = multiply(a,b)
    else:
        print("That is not working")
    
    print(f'\nResult: {result}\n') # Formatted string for clear, consistent output


    # Nested Loop: Validate the choice in Y and N
    while True:
        exit_choice = input("Do You Want To Continue? (Y,N): ").capitalize()
        if exit_choice in ["Y","N"]:
            break
        print("Error: Please enter Y or No")

    # Closing the program
    if exit_choice== "N":
        print ("GoodBye")
        break
    # Continue loop if Y, restarting for new inputs