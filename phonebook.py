contacts = []

def add_contact():
    name = input("name: ")
    Phone = input("phone number: ")
    contact = {"name": name, "phone": Phone}
    contacts.append(contact)
    print("contact added")

def search_contact():
    name = input("name for search: ")
    found = False
    for contact in contacts:
        if contact["name"] == name:
            print(f"{contact["name"]}: {contact["phone"]}")
            found = True
        if not found:
            print("contact not found")

def view_contacts():
    if not contacts:
        print("phone book is empty")
    else:
        print("---All Contacts")
        for contact in contacts:
            print(f"{contact["name"]}: {contact["phone"]}")

def menu():
    while True:
        print("\n---Phone Book---")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. View Contacts")
        print("4. Exit")

        choice = input("Select: ")
        if choice == "1":
            add_contact()
        elif choice == "2":
            search_contact()
        elif choice == "3":
            view_contacts()
        elif choice == "4":
            print("Goodbye")
            break
        else:
            print("invalid selection")

menu()