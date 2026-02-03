# Simple Calculator Project

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero!"
    return a / b

def clear():
    print("\nCalculator cleared.\n")

def main():
    while True:
        print("====== SIMPLE CALCULATOR ======")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Clear")
        print("6. Exit")
        
        choice = input("Choose operation (1-6): ").strip()
        
        if choice == "6":
            print("Exiting calculator. Goodbye!")
            break
        elif choice == "5":
            clear()
            continue
        elif choice in ["1", "2", "3", "4"]:
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input! Please enter numbers only.\n")
                continue
            
            if choice == "1":
                print(f"Result: {add(num1, num2)}\n")
            elif choice == "2":
                print(f"Result: {subtract(num1, num2)}\n")
            elif choice == "3":
                print(f"Result: {multiply(num1, num2)}\n")
            elif choice == "4":
                print(f"Result: {divide(num1, num2)}\n")
        else:
            print("Invalid choice! Please select 1-6.\n")
        
        cont = input("Do you want to continue? (y/n): ").strip().lower()
        if cont != "y":
            print("Exiting calculator. Goodbye!")
            break

if __name__ == "__main__":
    main()
