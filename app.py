# app.py - Simple Calculator App

def main():
    print("Welcome to Simple Calculator!")
    
    while True:
        print("\nOptions:")
        print("1. Add two numbers")
        print("2. Subtract two numbers")
        print("3. Exit")
        
        choice = input("Enter your choice (1-3): ")
        
        if choice == '1':
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            result = num1 + num2
            print(f"Result: {num1} + {num2} = {result}")
            
        elif choice == '2':
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            result = num1 - num2
            print(f"Result: {num1} - {num2} = {result}")
            
        elif choice == '3':
            print("Goodbye!")
            break
        # Add this to your calculator options
        elif choice == '3':
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
            result = num1 * num2
            print(f"Result: {num1} * {num2} = {result}")
            
        else:
            print("Invalid choice. Please try again.")
        

if __name__ == "__main__":
    main()