


class ComplexNumber:

    def __init__(self, real: float, imaginary: float):
        self.real = real
        self.imaginary = imaginary

    def add(self, other: "ComplexNumber") -> "ComplexNumber":
        new_real = self.real + other.real
        new_imaginary = self.imaginary + other.imaginary
        return ComplexNumber(new_real, new_imaginary)

    def __str__(self) -> str:
        if self.imaginary >= 0:
            return f"{self.real} + {self.imaginary}i"
        else:
            return f"{self.real} - {abs(self.imaginary)}i"

    def __repr__(self) -> str:
        return f"ComplexNumber({self.real}, {self.imaginary})"


def add_complex_numbers(c1: ComplexNumber, c2: ComplexNumber) -> ComplexNumber:
    return c1.add(c2)


def get_complex_from_user(label: str) -> ComplexNumber:
    while True:
        try:
            print(f"\nEnter {label}:")
            real = float(input("  Real part: "))
            imaginary = float(input("  Imaginary part: "))
            return ComplexNumber(real, imaginary)
        except ValueError:
            print("  Invalid input. Please enter numeric values. Try again.")


def main():
    print("=" * 45)
    print("   Complex Number Addition Program")
    print("   Student Number: 22297741")
    print("=" * 45)

    # --- Example additions ---
    print("\n--- Example Additions ---")

    num1 = ComplexNumber(3, 4)
    num2 = ComplexNumber(1, -2)
    result = add_complex_numbers(num1, num2)
    print(f"  ({num1}) + ({num2}) = {result}")


    # --- User input ---
    print("\n--- Enter Your Own Complex Numbers ---")
    user_num1 = get_complex_from_user("first complex number")
    user_num2 = get_complex_from_user("second complex number")
    user_result = add_complex_numbers(user_num1, user_num2)
    print(f"\n  Result: ({user_num1}) + ({user_num2}) = {user_result}")

    print("\n" + "=" * 45)


if __name__ == "__main__":
    main()
