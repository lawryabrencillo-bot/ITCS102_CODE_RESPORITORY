# menu_Abrencillo.py
# ============================================================
# 1. PRINT STATEMENTS
# ============================================================
def print_():
    while True:
        print("\n--- PRINT STATEMENTS ---")
        print("1. Basic Print")
        print("2. Multiple Print Statements")
        print("3. Printing with Special Characters")
        print("0. Return to Main Menu")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("\n--- Basic Print ---")
            print("Hello World!")
            print("Welcome to Python programming!")
            print("Hello sir this is my Final Project.")
        elif choice == "2":
            print("\n--- Multiple Print Statements ---")
            name = "John Lawry Abrencillo"
            course = "BSIT"
            section = "1C"
            adviser = "Sir Pogi Mesiera"
            print("Name:", name)
            print("Course:", course)
            print("section:", section)
            print("Subject: ITCS102")
            print("adviser:", adviser)
        elif choice == "3":
            print("\n--- Special Characters ---")
            print("Line 1 Keep Studying \nLine 2 Keep Coding \nLine 3 Don't give up ")
        elif choice == "0":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice. Please try again.")

print_()

def print_variable():
    while True:
        print("\n--- VARIABLES ---")
        print("1. Personal Information")
        print("2. Different Data Types")
        print("3. Changing Variable Values")
        print("0. Return to Main Menu")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("\n--- Personal Information ---")
            name = "Lawry"
            age = 18
            course = "BSIT"
            print("Name:", name)
            print("Age:", age)
            print("Course:", course)
        elif choice == "2":
            print("\n--- Different Data Types ---")
            name = "Lawry"
            age = 18
            height = 177.80
            is_student = True
            print("Name:", name, "| Type:", type(name))
            print("Age:", age, "| Type:", type(age))
            print("Height:", height, "| Type:", type(height))
            print("Student:", is_student, "| Type:", type(is_student))
        elif choice == "3":
            print("\n--- Changing Variable Values ---")
            score = 80
            print("Original score:", score)
            score = 95
            print("Updated score:", score)
        elif choice == "0":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice. Please try again.")

print_variable()

# ============================================================
# 3. OPERATORS
# ============================================================
def print_operator():
    while True:
        print("\n--- OPERATORS ---")
        print("1. Arithmetic Operators")
        print("2. Comparison Operators")
        print("3. Logical Operators")
        print("0. Return to Main Menu")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("\n--- Arithmetic Operators ---")
            a = 21
            b = 18
            print("Addition (+):", a + b)
            print("Subtraction (-):", a - b)
            print("Multiplication (*):", a * b)
            print("Division (/):", a / b)
            print("Floor Division (//):", a // b)
            print("Modulus (%):", a % b)
            print("Exponent (*):", a * b)
        elif choice == "2":
            print("\n--- Comparison Operators ---")
            x = 15
            y = 19
            print("x == y:", x == y)
            print("x != y:", x != y)
            print("x > y:", x > y)
            print("x < y:", x < y)
            print("x >= y:", x >= y)
            print("x <= y:", x <= y)
        elif choice == "3":
            print("\n--- Logical Operators ---")
            age = 19
            has_id = True
            print("AND (age >= 18 and has_id):", age >= 18 and has_id)
            print("OR (age >= 21 or has_id):", age >= 21 or has_id)
            print("NOT (not has_id):", not has_id)
        elif choice == "0":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice. Please try again.")

print_operator()

# ============================================================
# 4. CONDITIONALS
# ============================================================
def print_conditional():
    while True:
        print("\n--- CONDITIONALS ---")
        print("1. Pass or Fail")
        print("2. Number Checker")
        print("3. Age Classification")
        print("0. Return to Main Menu")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("\n--- Pass or Fail ---")
            raw = input("Enter grade (0-100): ").strip()
            try:
                grade = float(raw)
                if grade >= 75:
                    print("Result: PASSED")
                else:
                    print("Result: FAILED")
            except ValueError:
                print("Invalid input. Please enter a valid number.")
        elif choice == "2":
            print("\n--- Number Checker ---")
            raw = input("Enter a number: ").strip()
            try:
                num = float(raw)
                if num > 0:
                    print("The number is positive.")
                elif num < 0:
                    print("The number is negative.")
                else:
                    print("The number is zero.")
            except ValueError:
                print("Invalid input. Please enter a valid number.")
        elif choice == "3":
            print("\n--- Age Classification ---")
            raw = input("Enter your age: ").strip()
            if raw.isdigit():
                age = int(raw)
                if age < 13:
                    print("You are a child.")
                elif age < 20:
                    print("You are a teenager.")
                else:
                    print("You are an adult.")
            else:
                print("Invalid input. Please enter a whole number.")
        elif choice == "0":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice. Please try again.")

print_conditional()

# ============================================================
# 5. LOOPS
# ============================================================
def print_loop():
    while True:
        print("\n--- LOOPS ---")
        print("1. For Loop")
        print("2. While Loop")
        print("3. Countdown")
        print("0. Return to Main Menu")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("\n--- For Loop ---")
            for number in range(1, 6):
                print("Number:", number)
        elif choice == "2":
            print("\n--- While Loop ---")
            count = 1
            while count <= 5:
                print("Count:", count)
                count += 1
        elif choice == "3":
            print("\n--- Countdown ---")
            for i in range(5, 0, -1):
                print(i)
            print("Blast off!")
        elif choice == "0":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice. Please try again.")

print_loop()

# ============================================================
# 6. LISTS
# ============================================================
def print_list():
    while True:
        print("\n--- LISTS ---")
        print("1. Display a List")
        print("2. Add Items to a List")
        print("3. Remove an Item")
        print("0. Return to Main Menu")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("\n--- Display a List ---")
            fruits = ["Apple", "Banana", "Mango", "Orange"]
            print("Fruits:", fruits)
            print("First fruit:", fruits[0])
            print("Last fruit:", fruits[-1])
        elif choice == "2":
            print("\n--- Add Items to a List ---")
            fruits = ["Apple", "Banana", "Mango"]
            print("Original list:", fruits)
            new_fruit = input("Enter a fruit to add: ").strip()
            if new_fruit:
                fruits.append(new_fruit)
                print("Updated list:", fruits)
            else:
                print("No fruit entered.")
        elif choice == "3":
            print("\n--- Remove an Item ---")
            fruits = ["Apple", "Banana", "Mango", "Orange"]
            print("Original list:", fruits)
            rem_fruit = input("Enter fruit name to remove: ").strip()
            if rem_fruit in fruits:
                fruits.remove(rem_fruit)
                print("After removing:", fruits)
            else:
                print("Fruit not found in the list.")
        elif choice == "0":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid choice. Please try again.")

print_list()

# ============================================================
# 7. FUNCTIONS
# ============================================================
def greet_user(name):
    print(f"Hello, {name}! Welcome to Python.")

def add_numbers(a, b):
    return a + b

def function():
    while True:
        print("\n--- FUNCTIONS ---")
        print("1. Greeting Function")
        print("2. Addition Function")
        print("3. Function Explanation")
        print("0. Return to Main Menu")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("\n--- Greeting Function ---")
            user_name = input("Enter your name: ").strip()
            if not user_name:
                user_name = "Student"
            greet_user(user_name)

        elif choice == "2":
            print("\n--- Addition Function ---")
            n1_raw = input("Enter first number: ").strip()
            n2_raw = input("Enter second number: ").strip()

            try:
                num1 = float(n1_raw)
                num2 = float(n2_raw)
                total = add_numbers(num1, num2)
                print("Sum:", total)

            except ValueError:
                print("Invalid input. Please enter valid numbers.")

        elif choice == "3":
            print("\n--- Function Explanation ---")
            print("A function is a reusable block of code defined using 'def'.")
            print("It helps organize programs and avoid repeating code.")

        elif choice == "0":
            print("Returning to Main Menu...")
            break

        else:
            print("Invalid choice. Please try again.")

function()

# ============================================================
# 8. USER-DEFINED PYTHON PROGRAM RUNNER
# ============================================================
def run_user_code():
    print("\n=== RUN USER-DEFINED PYTHON PROGRAM ===")
    print("Type your Python code line by line.")
    print("Type 'END' on a new line to run, or 'CANCEL' to go back.")

    lines = []
    while True:
        line = input(">>> ")
        cmd = line.strip().upper()
        if cmd == "END":
            break
        if cmd == "CANCEL":
            print("Cancelled. Returning to Main Menu...")
            return
        lines.append(line)

    code = "\n".join(lines).strip()
    if not code:
        print("No code entered.")
        return

    print("\n--- Program Output ---")
    try:
        exec(code, {})
    except Exception as e:
        print("Error running your code:", e)
    print("----------------------")

# ============================================================
# 8. USER-DEFINED PYTHON PROGRAM RUNNER
# ============================================================
def run_user_code():
    print("\n=== RUN USER-DEFINED PYTHON PROGRAM ===")
    print("Type your Python code line by line.")
    print("Type 'END' on a new line to run, or 'CANCEL' to go back.")

    lines = []
    while True:
        line = input(">>> ")
        cmd = line.strip().upper()
        if cmd == "END":
            break
        if cmd == "CANCEL":
            print("Cancelled. Returning to Main Menu...")
            return
        lines.append(line)

    code = "\n".join(lines).strip()
    if not code:
        print("No code entered.")
        return

    print("\n--- Program Output ---")
    try:
        exec(code, {})
    except Exception as e:
        print("Error running your code:", e)
    print("----------------------")

# ============================================================
# MAIN MENU
# ============================================================
def main():
    while True:
        print("\n==========================================")
        print(" ITCS102: PYTHON FUNDAMENTALS")
        print(" INTERACTIVE MENU PROGRAM")
        print("==========================================")
        print("1. Print Statements")
        print("2. Variables")
        print("3. Operators")
        print("4. Conditionals")
        print("5. Loops")
        print("6. Lists")
        print("7. Functions")
        print("8. Run User-Defined Python Program")
        print("0. Exit")

        choice = input("Select an option (0-8): ").strip()

        if choice == "1":
            print_ex()
        elif choice == "2":
            variable_ex()
        elif choice == "3":
            operator_ex()
        elif choice == "4":
            conditional_ex()
        elif choice == "5":
            loop_ex()
        elif choice == "6":
            list_ex()
        elif choice == "7":
            function_ex()
        elif choice == "8":
            run_user_code()
        elif choice == "0":
            print("Thank you for exploring Python Fundamentals! Goodbye.")
            break
        else:
            print("Invalid choice! Please select a valid option from 0 to 8.")

if __name__ == "__main__":
    main()
