# Contact Book Application

FILE_NAME = "contacts.txt"

# Function to add contact
def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")

    with open(FILE_NAME, "a") as file:
        file.write(name + "," + phone + "\n")

    print("Contact Added Successfully!\n")


# Function to view contacts
def view_contacts():
    try:
        with open(FILE_NAME, "r") as file:
            contacts = file.readlines()

            if not contacts:
                print("No contacts found.\n")
                return

            print("\n--- Contact List ---")
            for contact in contacts:
                name, phone = contact.strip().split(",")
                print("Name:", name, "| Phone:", phone)

    except FileNotFoundError:
        print("No contact file found.\n")


# Function to search contact
def search_contact():
    search_name = input("Enter Name to Search: ")

    try:
        with open(FILE_NAME, "r") as file:
            contacts = file.readlines()

            found = False

            for contact in contacts:
                name, phone = contact.strip().split(",")

                if name.lower() == search_name.lower():
                    print("Contact Found!")
                    print("Name:", name)
                    print("Phone:", phone)
                    found = True

            if not found:  
                print("Contact not found.\n")

    except FileNotFoundError:
        print("No contact file found.\n")


# Main Menu
while True:
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        view_contacts()

    elif choice == "3":
        search_contact()

    elif choice == "4":
        print("Exiting Application...")
        break

    else:
        print("Invalid Choice!")