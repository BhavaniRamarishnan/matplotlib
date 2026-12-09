"""Math utility functions for basic arithmetic and averages."""


def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def average(numbers: list[float] | tuple[float, ...]) -> float:
    """Return the arithmetic mean of a non-empty sequence of numbers."""
    if not numbers:
        raise ValueError("numbers must not be empty")
    return sum(numbers) / len(numbers)


if __name__ == "__main__":
    # Runs only when math_tools.py is executed directly, not when imported.
    sample_sum = add(10, 25)
    sample_avg = average([10, 20, 30, 40])
    print(f"Direct module test -> add(10, 25) = {sample_sum}, average(...) = {sample_avg}")