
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
        command, *args = parse_input(user_input)

        if command in ["close", "exit"] and not args:
            print("Good bye!")
            break
        elif command == "hello" and not args:
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all" and not args:
            print(show_all(contacts))
        else:
            print("Invalid command.")

# Запуск програми при прямому виконанні файлу
if __name__ == "__main__":
    main()