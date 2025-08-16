contacts = []

def add_contact():
    pass

def search_contact():
    pass

def view_contacts():
    pass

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