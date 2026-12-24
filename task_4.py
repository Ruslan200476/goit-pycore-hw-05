def parse_input(user_input):
    # Розбиваємо введений рядок на команду та список аргументів
    cmd, *args = user_input.split()
    # Приводимо команду до нижнього регістру
    cmd = cmd.lower()
    return cmd, *args


def add_contact(args, contacts):
    # Перевіряємо, чи передано рівно два аргументи: ім'я та номер телефону
    if len(args) != 2:
        return "Give me name and phone please."
    name, phone = args
    # Робимо першу літеру імені великою для однакового формату запису
    name = name.capitalize()
    # Перевіряємо, чи не існує вже контакт із таким ім'ям
    if name in contacts:
        return "Contact already exists. Use 'change' to update."
    contacts[name] = phone
    return "Contact added."


def change_contact(args, contacts):
    # Перевіряємо, чи передано рівно два аргументи: ім'я та номер телефону
    if len(args) != 2:
        return "Give me name and phone please."
    name, phone = args
    # Робимо першу літеру імені великою для однакового формату запису
    name = name.capitalize()
    # Оновлюємо номер, лише якщо контакт існує у словнику
    if name in contacts:
        contacts[name] = phone
        return "Contact updated."
    return "Contact not found."


def show_phone(args, contacts):
    # Перевіряємо, чи передано рівно один аргумент: ім'я
    if len(args) != 1:
        return "Give me a name please."
    name = args[0]
    # Робимо першу літеру імені великою для однакового формату запису
    name = name.capitalize()
    # Повертаємо номер телефону або повідомлення, якщо контакт не знайдено
    if name in contacts:
        return contacts[name]
    return "Contact not found."


def show_all(contacts):
    # Якщо словник контактів порожній, повідомляємо про це
    if not contacts:
        return "No contacts found."

    lines = []
    # Формуємо рядок з усіма збереженими контактами
    for name, phone in contacts.items():
        lines.append(f"{name}: {phone}")
    return "\n".join(lines)


def main():
    print("Welcome to the assistant bot!")
    # Словник контактів створюємо до циклу, щоб він не очищувався.
    contacts = {}
    # Основний цикл запит-відповідь.
    while True:
        user_input = input("Enter a command: ")
        # Ігноруємо порожній ввід, щоб уникнути помилки розпакування у parse_input
        if not user_input.strip():
            continue
        command, *args = parse_input(user_input)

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
            print(show_all(contacts))
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
