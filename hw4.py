#!/usr/bin/env python3

def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except KeyError:
            return "Contact not found."
        except ValueError:
            # коли формат аргументів неправильний (напр. зайвих/невалідних значень)
            return "Give me name and phone please."
        except IndexError:
            # коли аргумент(и) взагалі не передані
            return "Enter the argument for the command"
    return inner


def parse_input(user_input: str):
    if not user_input.strip():
        return "", []  # пустой ввод
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


@input_error
def add_contact(args, contacts: dict) -> str:
    """add <name> <phone>"""
    if len(args) < 2:
        raise IndexError
    name, phone = args
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args, contacts: dict) -> str:
    """change <name> <new_phone>"""
    if len(args) < 2:
        raise IndexError
    name, new_phone = args
    if name not in contacts:
        raise KeyError
    contacts[name] = new_phone
    return "Contact updated."


@input_error
def show_phone(args, contacts: dict) -> str:
    """phone <name>"""
    if len(args) < 1:
        raise IndexError
    name = args[0]
    if name not in contacts:
        raise KeyError
    return contacts[name]


@input_error
def show_all(contacts: dict) -> str:
    """all"""
    if not contacts:
        return "No contacts yet."
    lines = [f"{name}: {phone}" for name, phone in contacts.items()]
    return "\n".join(lines)


def help_text() -> str:
    return (
        "Available commands:\n"
        "  hello                         -> How can I help you?\n"
        "  add <name> <phone>            -> add new contact\n"
        "  change <name> <new_phone>     -> update contact phone\n"
        "  phone <name>                  -> show contact phone\n"
        "  all                           -> list all contacts\n"
        "  help                          -> show this help\n"
        "  close | exit                  -> quit"
    )


def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    print('Type "help" to see commands.')

    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ("close", "exit"):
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
            print(show_all(contacts))

        elif command == "help":
            print(help_text())

        elif command == "":
            # просто Enter — нічого не робимо
            continue

        else:
            print("Invalid command. Type 'help'.")

if __name__ == "__main__":
    main()
