import os

FILE_NAME = "contacts.txt"

def load_contacts():
    contacts = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            for line in file:
                name, phone, email = line.strip().split(",")
                contacts.append({"name": name, "phone": phone, "email": email})
    return contacts

def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        for c in contacts:
            file.write(f"{c['name']},{c['phone']},{c['email']}\n")

def add_contact(contacts):
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")
    contacts.append({"name": name, "phone": phone, "email": email})
    save_contacts(contacts)
    print("✅ Contact added successfully!")

def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
    else:
        for i, c in enumerate(contacts, start=1):
            print(f"{i}. {c['name']} | {c['phone']} | {c['email']}")

def delete_contact(contacts):
    view_contacts(contacts)
    index = int(input("Enter contact number to delete: ")) - 1
    if 0 <= index < len(contacts):
        contacts.pop(index)
        save_contacts(contacts)
        print("❌ Contact deleted!")

def main():
    contacts = load_contacts()
    while True:
        print("\n📞 Contact Management System")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Delete Contact")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            delete_contact(contacts)
        elif choice == "4":
            print("👋 Exiting...")
            break
        else:
            print("Invalid choice!")

main()
