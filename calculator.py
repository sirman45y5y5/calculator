def calculate(a: float, b: float, operator: str) -> float:
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return a / b
    else:
        raise ValueError(f"Unsupported operator: '{operator}'")


MEMORY = 0.0

def main() -> None:
    print("Simple Calculator (+, -, *, /) — type 'q' to quit")
    print("Commands: 'm' to save result, 'mr' to recall memory")

    while True:
        first_input = input("\nEnter first number: ").strip()
        if first_input.lower() == "q":
            break

        operator = input("Enter operator (+, -, *, /): ").strip()
        if operator.lower() == "m":
            if MEMORY is not None:
                print(f"Memory saved: {MEMORY}")
            else:
                print("No memory value to save")
            continue
        if operator.lower() == "mr":
            if MEMORY is not None:
                print(f"Recalled from memory: {MEMORY}")
            else:
                print("Memory is empty")
            continue
        if operator.lower() == "q":
            break

        second_input = input("Enter second number: ").strip()
        if second_input.lower() == "q":
            break

        try:
            num1 = float(first_input)
            num2 = float(second_input)
            result = calculate(num1, num2, operator)
            print(f"Result: {result}")
        except ValueError as err:
            print(f"Input error: {err}")
        except ZeroDivisionError as err:
            print(f"Math error: {err}")


if __name__ == "__main__":
    main()
