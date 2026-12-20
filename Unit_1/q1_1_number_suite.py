# Name: Anshika Gupta | Roll No: RU-25-10238 | Unit: 1 | Question: 1.1
# Menu-Driven Number Theory & Pattern Suite

def get_int(prompt):
    """Take input with explicit type casting and validation."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input! Please enter an integer.")

def prime_factors_and_check():
    n = get_int("Enter a number (>1): ")
    if n < 2:
        print("Number must be greater than 1.")
        return
    is_prime = True
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            is_prime = False
            break
    print(n, "is Prime" if is_prime else "is NOT Prime")
    factors, temp, d = [], n, 2
    while temp > 1:
        while temp % d == 0:
            factors.append(d)
            temp //= d
        d += 1
    print("Prime factors:", factors)

def armstrong_palindrome():
    n = get_int("Enter a non-negative number: ")
    if n < 0:
        print("Negative numbers not allowed.")
        return
    digits = str(n)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)
    print(n, "is Armstrong" if total == n else "is NOT Armstrong")
    print(n, "is Palindrome" if digits == digits[::-1] else "is NOT Palindrome")

def gcd_lcm():
    a, b = get_int("Enter first number: "), get_int("Enter second number: ")
    x, y = abs(a), abs(b)
    while y:
        x, y = y, x % y
    gcd = x
    lcm = abs(a * b) // gcd if gcd else 0
    print(f"GCD = {gcd}, LCM = {lcm}")

def pyramid():
    rows = get_int("Enter number of rows: ")
    for i in range(1, rows + 1):
        for _ in range(rows - i):
            print(" ", end=" ")
        for j in range(1, i + 1):
            print(j, end=" ")
        for j in range(i - 1, 0, -1):
            print(j, end=" ")
        print()

while True:
    print("\n--- MENU ---")
    print("1. Prime factors & prime check\n2. Armstrong & Palindrome\n3. GCD/LCM")
    print("4. Numeric pyramid\n5. Future option\n6. Exit")
    choice = input("Enter choice: ")
    if choice not in ("1", "2", "3", "4", "5", "6"):
        print("Invalid choice! Try again.")
        continue          
    if choice == "1":
        prime_factors_and_check()
    elif choice == "2":
        armstrong_palindrome()
    elif choice == "3":
        gcd_lcm()
    elif choice == "4":
        pyramid()
    elif choice == "5":
        pass              
    else:
        print("Goodbye!")
        break
