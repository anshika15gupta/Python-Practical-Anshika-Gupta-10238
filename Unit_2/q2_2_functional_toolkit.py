# Name: Anshika Gupta | Roll No: RU-25-10238 | Unit: 2 | Question: 2.2
# Functional Data Pipeline & Recursive Toolkit

operations = 0   # global counter

def count_op():
    global operations
    operations += 1

def fibonacci(n):
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)

def list_sum(lst):
    return 0 if not lst else lst[0] + list_sum(lst[1:])

def binary_search(lst, key, low=0, high=None):
    if high is None:
        high = len(lst) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == key:
        return mid
    if lst[mid] < key:
        return binary_search(lst, key, mid + 1, high)
    return binary_search(lst, key, low, mid - 1)

def greet(name, greeting="Hello", punctuation="!"):
    """Default & keyword arguments."""
    local_var = "I am local"          # local scope
    count_op()
    return f"{greeting}, {name}{punctuation}"

def read_list():
    return [int(x) for x in input("Enter numbers separated by space: ").split()]

def recursion_menu():
    n = int(input("Enter n: "))
    print("Fibonacci series:", [fibonacci(i) for i in range(n)])
    print("Factorial:", factorial(n))
    lst = sorted(read_list())
    print("Recursive sum:", list_sum(lst))
    key = int(input("Search key: "))
    idx = binary_search(lst, key)
    print("Found at index", idx, "in", lst) if idx != -1 else print("Not found in", lst)
    count_op()

def args_scope_menu():
    print(greet("Anshika"))
    print(greet("Anshika", greeting="Namaste"))
    print(greet(punctuation="...", name="Student"))
    print("Total operations executed so far (global):", operations)

def pipeline_menu():
    data = read_list()
    cleaned = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: x * 0.9, cleaned))
    squared = list(map(lambda x: x ** 2, evens))
    print("Original         :", data)
    print("Non-negative     :", cleaned)
    print("Evens            :", evens)
    print("10% discounted   :", discounted)
    print("Squares of evens :", squared)
    count_op()

while True:
    print("\n1. Recursion toolkit\n2. Arguments & scope\n3. Lambda/map/filter pipeline\n4. Exit")
    ch = input("Choice: ")
    if ch == "1": recursion_menu()
    elif ch == "2": args_scope_menu()
    elif ch == "3": pipeline_menu()
    elif ch == "4":
        print("Total operations executed:", operations)
        break
    else: print("Invalid choice")
