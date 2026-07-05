"""Greet Tia and display her profile in a table."""


def display_table(data):
    """Display key-value data in a simple tabular format."""
    field_width = max(len(field) for field in data) + 2
    value_width = max(len(str(value)) for value in data.values()) + 2

    separator = "+" + "-" * (field_width + 2) + "+" + "-" * (value_width + 2) + "+"
    print(separator)
    print(f"| {'Field':<{field_width}} | {'Value':<{value_width}} |")
    print(separator)
    for field, value in data.items():
        print(f"| {field:<{field_width}} | {str(value):<{value_width}} |")
    print(separator)


def main():
    print("Hello, Tia!")
    print("Please share a few details about yourself.\n")

    age = input("What is your age? ").strip()
    profession = input("What is your profession? ").strip()
    place_of_birth = input("Where were you born? ").strip()

    profile = {
        "Name": "Tia",
        "Age": age,
        "Profession": profession,
        "Place of Birth": place_of_birth,
    }

    print("\nHere is your profile:\n")
    display_table(profile)


if __name__ == "__main__":
    main()
