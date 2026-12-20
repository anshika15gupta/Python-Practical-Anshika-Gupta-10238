# Name: Anshika Gupta | Roll No: RU-25-10238 | Unit: 2 | Question: 2.3
# Fault-Tolerant Scientific Calculator & Logger
import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""

history = []

def calculate(op, a, b=None):
    if op == "+": return a + b
    if op == "-": return a - b
    if op == "*": return a * b
    if op == "/": return a / b                  # may raise ZeroDivisionError
    if op == "pow": return math.pow(a, b)       # may raise OverflowError
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take sqrt of a negative number")
        return math.sqrt(a)
    if op == "log": return math.log(a)          # ValueError if a <= 0
    if op == "sin": return math.sin(math.radians(a))
    if op == "cos": return math.cos(math.radians(a))
    if op == "tan": return math.tan(math.radians(a))
    raise ValueError("Unknown operation")

BINARY = {"+", "-", "*", "/", "pow"}
while True:
    op = input("\nOperation (+ - * / pow sqrt log sin cos tan, 'history', 'quit'): ").strip().lower()
    if op == "quit":
        break
    if op == "history":
        for i, h in enumerate(history, 1):
            print(i, h)
        continue
    try:
        a = float(input("Enter number: "))
        b = float(input("Enter second number: ")) if op in BINARY else None
        result = calculate(op, a, b)
    except ValueError as e:
        print("ValueError:", e)
    except ZeroDivisionError:
        print("ZeroDivisionError: cannot divide by zero")
    except OverflowError:
        print("OverflowError: result too large")
    except NegativeSqrtError as e:
        print("NegativeSqrtError:", e)
    else:
        print("Result =", result)
        history.append({"op": op, "a": a, "b": b, "result": result})
    finally:
        print(f"[Audit] Valid calculations stored so far: {len(history)}")
