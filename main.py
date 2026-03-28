from contact_manager import ContactManager, validate_email, validate_phone
from utils import format_contact

manager = ContactManager()

def menu():
    print("\n=== CONTACT BOOK ===")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Edit Contact")
    print("4. Delete Contact")
    print("5. Search Contact")
    print("6. Exit")
    return input("Choose an option: ")

def run():
    while True:
        choice = menu()

        if choice == "1":
            name = input("Name: ")
            email = input("Email: ")
            phone = input("Phone: ")
            category = input("Category (optional): ") or "General"

            if not validate_email(email):
                print("Invalid email!")
                continue
            if not validate_phone(phone):
                print("Invalid phone number!")
                continue

            manager.add_contact(name, email, phone, category)
            print("Contact added!")

        elif choice == "2":
            for i, c in enumerate(manager.contacts):
                print(format_contact(c, i))

        elif choice == "3":
            index = int(input("Enter contact index to edit: "))
            name = input("New Name (leave blank to keep): ")
            email = input("New Email (leave blank to keep): ")
            phone = input("New Phone (leave blank to keep): ")
            category = input("New Category (leave blank to keep): ")
            manager.edit_contact(index, name or None, email or None, phone or None, category or None)
            print("Contact updated!")

        elif choice == "4":
            index = int(input("Enter contact index to delete: "))
            manager.delete_contact(index)
            print("Contact deleted!")

        elif choice == "5":
            keyword = input("Search by name, email, or phone: ")
            results = manager.search_contacts(keyword)
            if results:
                for i, c in enumerate(results):
                    print(format_contact(c))
            else:
                print("No contacts found!")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    run()