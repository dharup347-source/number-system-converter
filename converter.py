"""
Number System Converter
A beginner project for Electronics & VLSI students.
"""

def binary_to_decimal(binary):
    return int(binary, 2)

def decimal_to_binary(decimal):
    return bin(decimal)[2:]

def decimal_to_hex(decimal):
    return hex(decimal)[2:].upper()

def hex_to_decimal(hex_value):
    return int(hex_value, 16)

def binary_to_hex(binary):
    decimal = binary_to_decimal(binary)
    return decimal_to_hex(decimal)

def hex_to_binary(hex_value):
    decimal = hex_to_decimal(hex_value)
    return decimal_to_binary(decimal)


def main():
    while True:
        print("\n" + "=" * 40)
        print("     NUMBER SYSTEM CONVERTER")
        print("=" * 40)
        print("1. Binary to Decimal")
        print("2. Decimal to Binary")
        print("3. Decimal to Hexadecimal")
        print("4. Hexadecimal to Decimal")
        print("5. Binary to Hexadecimal")
        print("6. Hexadecimal to Binary")
        print("7. Exit")
        print("=" * 40)

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "7":
            print("Goodbye!")
            break

        try:
            if choice == "1":
                binary = input("Enter Binary number: ").strip()
                result = binary_to_decimal(binary)
                print(f"Result: {result}")

            elif choice == "2":
                decimal = int(input("Enter Decimal number: ").strip())
                result = decimal_to_binary(decimal)
                print(f"Result: {result}")

            elif choice == "3":
                decimal = int(input("Enter Decimal number: ").strip())
                result = decimal_to_hex(decimal)
                print(f"Result: {result}")

            elif choice == "4":
                hex_value = input("Enter Hexadecimal number: ").strip()
                result = hex_to_decimal(hex_value)
                print(f"Result: {result}")

            elif choice == "5":
                binary = input("Enter Binary number: ").strip()
                result = binary_to_hex(binary)
                print(f"Result: {result}")

            elif choice == "6":
                hex_value = input("Enter Hexadecimal number: ").strip()
                result = hex_to_binary(hex_value)
                print(f"Result: {result}")

            else:
                print("Invalid choice. Please select 1-7.")

        except ValueError:
            print("Invalid input! Please enter a valid number.")


if __name__ == "__main__":
    main()
