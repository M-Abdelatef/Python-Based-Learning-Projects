# Bitwise Calculator Python
# A command-line tool to perform bitwise operations (&, |, ^, <<, >>) on two integers,
# displaying results in decimal and binary. Features robust input validation, dynamic
# binary padding, and user-friendly output.

def to_binary(n, pad=8):
    """Convert integer to binary string, padded to at least `pad` digits or enough to
    represent the number fully. For negative numbers, uses two's complement representation.
    Args:
        n (int): Integer to convert.
        pad (int): Minimum number of bits for padding (default 8).
    Returns:
        str: Binary string, padded or with minus sign for negative numbers.
    """
    if n < 0:
        # Negative numbers use two's complement in Python; show as -bin(abs(n)) for clarity
        return f"{bin(-n)[2:].zfill(pad)}"
    # Calculate padding to fit the number or use minimum pad
    required_pad = max(pad, len(bin(n)[2:]))
    return bin(n)[2:].zfill(required_pad)

def bit_and(a, b):
    """Perform bitwise AND operation.
    Args:
        a (int): First integer.
        b (int): Second integer.
    Returns:
        int: Result of a & b.
    """
    return a & b

def bit_or(a, b):
    """Perform bitwise OR operation.
    Args:
        a (int): First integer.
        b (int): Second integer.
    Returns:
        int: Result of a | b.
    """
    return a | b

def bit_xor(a, b):
    """Perform bitwise XOR operation.
    Args:
        a (int): First integer.
        b (int): Second integer.
    Returns:
        int: Result of a ^ b.
    """
    return a ^ b

def bit_left(a, b):
    """Perform left shift operation, validating non-negative shift amount.
    Args:
        a (int): Integer to shift.
        b (int): Number of positions to shift.
    Returns:
        int: Result of a << b.
    Raises:
        ValueError: If shift amount (b) is negative.
    """
    if b < 0:
        raise ValueError("Shift amount must be non-negative")
    return a << b

def bit_right(a, b):
    """Perform right shift operation, validating non-negative shift amount.
    Args:
        a (int): Integer to shift.
        b (int): Number of positions to shift.
    Returns:
        int: Result of a >> b.
    Raises:
        ValueError: If shift amount (b) is negative.
    """
    if b < 0:
        raise ValueError("Shift amount must be non-negative")
    return a >> b

def get_input(prompt):
    """Get and validate integer input from the user.
    Args:
        prompt (str): Prompt to display to the user.
    Returns:
        int: Valid integer input.
    """
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Error: Please enter a valid integer.")

def get_operation():
    """Get and validate bitwise operation from the user.
    Returns:
        str: Valid operation symbol (&, |, ^, <<, >>).
    """
    valid_ops = ["&", "|", "^", "<<", ">>"]
    prompt = "Choose operation (AND=&, OR=|, XOR=^, LeftShift=<<, RightShift=>>): "
    while True:
        op = input(prompt)
        if op in valid_ops:
            return op
        print("Error: Choose a valid operation (&, |, ^, <<, >>).")

def main():
    """Main function to orchestrate the bitwise calculator. Handles user input,
    operation execution, and output display. Continues until user chooses to exit.
    """
    # Dictionary to map operations to functions and names
    op_map = {
        "&": (bit_and, "AND Operation (sets 1 if both bits are 1)"),
        "|": (bit_or, "OR Operation (sets 1 if at least one bit is 1)"),
        "^": (bit_xor, "XOR Operation (sets 1 if exactly one bit is 1)"),
        "<<": (bit_left, "Left Shift Operation (shifts bits left, fills with 0s)"),
        ">>": (bit_right, "Right Shift Operation (shifts bits right, fills with sign bit)")
    }

    print("Bitwise Operations Calculator")
    print("-" * 40)
    print("Enter two integers and choose a bitwise operation.")
    
    while True:
        # Get inputs
        a = get_input("Enter the first number: ")
        b = get_input("Enter the second number: ")
        op = get_operation()

        # Calculate dynamic padding based on input sizes
        pad = max(8, len(bin(max(abs(a), abs(b)))[2:]))

        try:
            # Execute operation
            func, op_name = op_map[op]
            result = func(a, b)
            # Convert to binary with dynamic padding
            a_bin = to_binary(a, pad)
            b_bin = to_binary(b, pad)
            result_bin = to_binary(result, pad)

            # Display results with aligned formatting
            print(f"\n{op_name}:")
            print(f'{"First number":>12}: {a:<10}  (Binary: {a_bin})')
            print(f'{"Second number":>12}: {b:<10} (Binary: {b_bin})')
            print(f'{"Result":>12}: {result:<10}  (Binary: {result_bin})')
            print("-" * 50)

        except ValueError as e:
            print(f"Error: {e}. Please try again.")
            continue

        # Ask to continue
        while True:
            choice = input("Run again? (Y/N): ").upper()
            if choice in ["Y", "N"]:
                break
            print("Error: Enter 'Y' for yes or 'N' for no.")
        
        if choice == "N":
            print("Goodbye!")
            break
        print("\nStarting new calculation...")
        print("-" * 50)

if __name__ == "__main__":
    main()