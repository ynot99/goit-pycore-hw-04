import colorama
from faker import Faker

type Args = list[str]
type Contacts = dict[str, str]
type Message = str


def parse_input(user_input: str):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


def add_contact(args: Args, contacts: Contacts) -> Message:
    try:
        name, phone = args
    except ValueError:
        return "Invalid input. Correct usage: add <name> <phone>"

    if name in contacts:
        return (
            'Contact already exists. Use "change" command to modify the phone number.'
        )

    contacts[name] = phone
    return "Contact added."


def get_all(_: Args, contacts: Contacts) -> Message:
    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())


def show_phone(args: Args, contacts: Contacts) -> Message:
    try:
        return contacts.get(args[0], "Contact not found.")
    except IndexError:
        return "Invalid input. Correct usage: phone <name>"


def change_contact(args: Args, contacts: Contacts) -> Message:
    try:
        name, new_phone = args[0], args[1]
        if name not in contacts:
            return "Contact not found."
        contacts[name] = new_phone
        return "Contact changed."
    except IndexError:
        return "Invalid input. Correct usage: change <name> <new_phone>"


def main():
    contacts: Contacts = {}

    faker = Faker()
    for _ in range(10):
        contacts[faker.first_name()] = faker.phone_number()

    del faker

    print("Welcome to the assistant bot!")
    while True:
        user_input = input(
            f"{colorama.Fore.YELLOW}Enter a command: {colorama.Style.RESET_ALL}"
        )
        try:
            command, *args = parse_input(user_input)
        except ValueError:
            print("Empty input. Please enter a command.")
            continue

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(get_all(args, contacts))
        else:
            print(
                """
                Invalid command. Available commands:
                hello
                add <name> <phone>
                change <name> <new_phone>
                phone <name>
                all
                close
                exit
                """.strip()
            )


if __name__ == "__main__":
    main()
