print("Abedin Joynal")
print("29th August 2026")

import datetime
from utils import add, subtract, multiply, divide

def main():
    print("Name: Abedin-lab")
    print(f"Today's date: {datetime.date.today()}")
    
    # Basic Calculator Operations
    a, b = 15, 5
    print(f"\nCalculator Operations:")
    print(f"{a} + {b} = {add(a, b)}")
    print(f"{a} - {b} = {subtract(a, b)}")
    print(f"{a} * {b} = {multiply(a, b)}")
    print(f"{a} / {b} = {divide(a, b)}")

    # Error Handling Demonstration
    print("\nError Handling Demonstration:")
    try:
        print(f"15 / 0 = {divide(15, 0)}")
    except ValueError as e:
        print(f"Caught expected error: {e}")

if __name__ == "__main__":
    main()