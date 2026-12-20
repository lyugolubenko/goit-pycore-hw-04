"""Консольний бот-помічник для керування контактами.

Бот дозволяє додавати контакти, змінювати номери телефонів,
знаходити контакти за іменем та переглядати всі контакти.

Запуск програми з кореневої директорії проєкту:

    python task_4/task_4.py

Доступні команди:

    hello                  - привітання з ботом
    add <name> <phone>     - додати новий контакт
    change <name> <phone>  - змінити номер телефону
    phone <name>           - показати номер телефону
    all                    - показати всі контакти
    close                  - завершити роботу бота
    exit                   - завершити роботу бота

Приклади використання:

    hello
    add Lyu 1234567890
    phone Lyu
    change Lyu 0987654321
    all
    exit
"""

def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.lower()
    return cmd, *args


# Додаємо новий контакт до словника
def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact added."


# Змінюємо номер телефону існуючого контакту
def change_contact(args, contacts):
    name, phone = args

    # Перевіряємо, чи існує контакт
    if name in contacts:
        contacts[name] = phone
        return "Contact updated."
    else:
        return f"Error: Contact '{name}' not found."


# Шукаємо номер телефону за іменем
def show_phone(args, contacts):
    name = args[0]

    if name in contacts:
        return contacts[name]
    else:
        return f"Error: Contact '{name}' not found."


# Показуємо всі контакти
def show_all(contacts):
    if not contacts:
        return "No contacts found."

    result = []

    # Перебираємо імена та номери телефонів
    for name, phone in contacts.items():
        result.append(f"{name}: {phone}")

    # Об'єднуємо всі контакти в один рядок з переносами рядків
    return "\n".join(result)


# Основна функція, яка запускає програму
def main():
    contacts = {}
    print("Welcome to the assistant bot!")

    # Запускаємо нескінченний цикл для обробки команд користувача
    while True:
        user_input = input("Enter a command: ")

        # Перевіряємо, чи введення не порожнє
        if not user_input.strip():
            print("Invalid command.")
            continue

        command, *args = parse_input(user_input)

        if command in ["close", "exit"] and not args:
            print("Good bye!")
            break

        elif command == "hello" and not args:
            print("How can I help you?")

        # Перевіряємо наявність імені та номера телефону
        elif command == "add" and len(args) == 2:
            print(add_contact(args, contacts))

        # Перевіряємо наявність імені та нового номера телефону
        elif command == "change" and len(args) == 2:
            print(change_contact(args, contacts))

        # Перевіряємо наявність імені контакту
        elif command == "phone" and len(args) == 1:
            print(show_phone(args, contacts))

        elif command == "all" and not args:
            print(show_all(contacts))

        else:
            print("Invalid command.")


# Прямий запуск програми
if __name__ == "__main__":
    main()