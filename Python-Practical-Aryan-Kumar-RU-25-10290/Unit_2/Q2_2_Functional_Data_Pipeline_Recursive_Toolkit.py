# Name: Aryan Kumar
# Roll Number: RU-25-10290
# Unit: 2
# Question Number: 2.2
# Functional Data Pipeline & Recursive Toolkit

operation_count = 0

def track_operation():
    global operation_count
    operation_count += 1

def factorial(n):
    track_operation()
    if n < 0: raise ValueError("Factorial is not defined for negative integers.")
    return 1 if n <= 1 else n * factorial(n - 1)

def fibonacci(n):
    track_operation()
    if n < 0: raise ValueError("Enter a non-negative position.")
    if n <= 1: return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def recursive_sum(values):
    track_operation()
    return 0 if not values else values[0] + recursive_sum(values[1:])

def binary_search(values, target, low=0, high=None):
    track_operation()
    if high is None: high = len(values) - 1
    if low > high: return -1
    mid = (low + high) // 2
    if values[mid] == target: return mid
    if target < values[mid]: return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def greet(message="Welcome", *, name="Student"):
    return f"{message}, {name}!"

def pipeline(numbers):
    clean = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    discounted = list(map(lambda x: round(x * 0.90, 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    return clean, evens, discounted, squared

def main():
    while True:
        print("\n--- FUNCTIONAL DATA TOOLKIT ---")
        print("1. Fibonacci  2. Factorial  3. Recursive list sum")
        print("4. Recursive binary search  5. Lambda/filter/map pipeline")
        print("6. Scope and arguments demo  0. Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                n = int(input("Position: "))
                print("Fibonacci:", [fibonacci(i) for i in range(n)])
            elif choice == "2":
                print("Factorial:", factorial(int(input("Number: "))))
            elif choice == "3":
                values = list(map(int, input("Enter integers separated by spaces: ").split()))
                print("Recursive sum:", recursive_sum(values))
            elif choice == "4":
                values = sorted(map(int, input("Enter integers separated by spaces: ").split()))
                target = int(input("Target: "))
                print("Sorted list:", values, "| Index:", binary_search(values, target))
            elif choice == "5":
                values = list(map(float, input("Enter numbers separated by spaces: ").split()))
                clean, evens, discounted, squared = pipeline(values)
                print("Clean non-negative values:", clean)
                print("Even values:", evens)
                print("10% discounted values:", discounted)
                print("Squared even values:", squared)
            elif choice == "6":
                local_message = greet(name="Aryan")
                print(local_message)
                print("Default argument:", greet())
                print("Global operation counter:", operation_count)
            elif choice == "0":
                print("Exiting toolkit.")
                break
            else:
                print("Invalid choice.")
        except (ValueError, RecursionError) as error:
            print("Input/processing error:", error)
        print("Operations executed so far:", operation_count)

if __name__ == "__main__":
    main()
