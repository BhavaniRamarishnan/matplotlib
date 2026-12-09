from utils.math_tools import add, average


def main() -> None:
    total = add(15, 30)
    mean_val = average([12, 18, 24, 36])

    print(f"Sum: {total}")
    print(f"Average: {mean_val}")


if __name__ == "__main__":
    main()