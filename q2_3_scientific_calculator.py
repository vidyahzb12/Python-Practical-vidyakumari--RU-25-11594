# Name: Your Name | Roll No: Your RollNo | Unit: 2 | Question: 2.3
# Fault-Tolerant Scientific Calculator & Logger
import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


history = []


def calculate(op, a, b=None):
    if op == "add": return a + b
    if op == "sub": return a - b
    if op == "mul": return a * b
    if op == "div": return a / b
    if op == "pow": return math.pow(a, b)
    if op == "sqrt":
        if a < 0: raise NegativeSqrtError("Cannot take sqrt of a negative number")
        return math.sqrt(a)
    if op == "log": return math.log(a) if b is None else math.log(a, b)
    if op == "sin": return math.sin(math.radians(a))
    if op == "cos": return math.cos(math.radians(a))
    if op == "tan": return math.tan(math.radians(a))
    raise ValueError(f"Unknown operation '{op}'")


UNARY = {"sqrt", "sin", "cos", "tan", "log"}
print("Operations: add sub mul div pow sqrt log sin cos tan | 'quit' to exit")
print("(trig functions take degrees; log is natural, optional 2nd arg = base)")
while True:
    op = input("\nOperation: ").strip().lower()
    if op == "quit":
        break
    try:
        if op not in UNARY | {"add", "sub", "mul", "div", "pow"}:
            raise ValueError(f"Unknown operation '{op}'")
        a = float(input("First number: "))
        b = None
        if op not in UNARY or op == "log":
            raw = input("Second number" + (" (blank for natural log): " if op == "log" else ": "))
            b = float(raw) if raw.strip() else None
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
        print(f"[audit] operations logged so far: {len(history)}")

print("\n--- HISTORY ---")
for i, h in enumerate(history, 1):
    print(f"{i}. {h['op']}({h['a']}{', ' + str(h['b']) if h['b'] is not None else ''}) = {h['result']}")
