"""Greet the candidates and display their profile in a table."""


def prompt_for_input(prompt):
    """Prompt until the user provides non-empty input."""
    while True:
        try:
            value = input(prompt).strip()
        except EOFError:
            print("\nInput required. Please run this script in an interactive terminal.")
            raise SystemExit(1) from None
        if value:
            return value
        print("Input cannot be empty. Please try again.")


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
    name = prompt_for_input("What is your name? ")
    print(f"Hello, {name}!")
    print("Please share a few details about yourself.\n")

    age = prompt_for_input("What is your age? ")
    profession = prompt_for_input("What is your profession? ")
    place_of_birth = prompt_for_input("Where were you born? ")

    profile = {
        "Name": name,
        "Age": age,
        "Profession": profession,
        "Place of Birth": place_of_birth,
    }

    print("\nHere is your profile:\n")
    display_table(profile)


if __name__ == "__main__":
    main()
