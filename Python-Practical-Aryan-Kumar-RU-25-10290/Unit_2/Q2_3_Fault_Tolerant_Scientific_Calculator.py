# Name: Aryan Kumar
# Roll Number: RU-25-10290
# Unit: 2
# Question Number: 2.3
# Fault-Tolerant Scientific Calculator & Logger

import math
from calculator_utils import calculate, NegativeSqrtError

def main():
    history = []
    print("--- SCIENTIFIC CALCULATOR ---")
    print("Operations: add, subtract, multiply, divide, power, sqrt, log, sin, cos, tan")
    while True:
        operation = input("\nOperation (or exit): ").strip().lower()
        if operation == "exit":
            break
        try:
            a = float(input("First value: "))
            if operation in {"sqrt", "log", "sin", "cos", "tan"}:
                result = calculate(operation, a)
                expression = f"{operation}({a})"
            else:
                b = float(input("Second value: "))
                result = calculate(operation, a, b)
                expression = f"{a} {operation} {b}"
            if isinstance(result, complex):
                print("Complex result:", result)
            else:
                print("Result:", result)
            history.append({"expression": expression, "result": str(result)})
        except ZeroDivisionError:
            print("Error: Division by zero is not allowed.")
        except NegativeSqrtError as error:
            print("Custom error:", error)
        except OverflowError:
            print("Error: Result is too large.")
        except ValueError as error:
            print("Input/operation error:", error)
        except Exception as error:
            print("Unexpected error:", error)
        else:
            print("Calculation completed successfully.")
        finally:
            print("Audit status: calculation attempt recorded.")

    print("\n--- VALID CALCULATION HISTORY ---")
    for item in history:
        print(f"{item['expression']} = {item['result']}")
    print("Valid calculations:", len(history))

if __name__ == "__main__":
    main()
