
import json
import os

# JSON file to store contacts
FILE_NAME = "contacts.json"


# Function 1: Load contacts from JSON
def load_contacts():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            return []

        # Check that every contact has the required fields
        if not all(
            isinstance(contact, dict)
            and all(key in contact for key in ("name", "phone", "email"))
            for contact in data
        ):
            return []

        return data

    except (json.JSONDecodeError, OSError):
        print("Contact file is missing or damaged. Starting with an empty book.")
        return []


# Function 2: Save contacts to JSON
def save_contacts(contacts):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(contacts, file, indent=4)

    print("Contacts saved successfully!")


# Function 3: Add a contact
def add_contact(contacts):
    print("\n----- ADD CONTACT -----")

    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()

    if not name or not phone or not email:
        print("All fields are required!")
        return

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    save_contacts(contacts)


# Function 4: List all contacts
def list_contacts(contacts):
    print("\n----- CONTACT LIST -----")

    if not contacts:
        print("No contacts found.")
        return

    for index, contact in enumerate(contacts, start=1):
        print(f"\nContact {index}")
        print("Name :", contact["name"])
        print("Phone:", contact["phone"])
        print("Email:", contact["email"])


# Function 5: Search contacts by partial name
def search_contact(contacts):
    print("\n----- SEARCH CONTACT -----")

    search_name = input("Enter name to search: ").strip().casefold()

    if not search_name:
        print("Please enter a name to search.")
        return

    found = False

    for contact in contacts:
        if search_name in contact["name"].casefold():
            print("\nContact Found!")
            print("Name :", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            found = True

    if not found:
        print("No matching contact found.")


# Function 6: Edit a contact
def edit_contact(contacts):
    print("\n----- EDIT CONTACT -----")

    search_name = input("Enter name to edit: ").strip().casefold()

    matches = [
        contact for contact in contacts
        if search_name and search_name in contact["name"].casefold()
    ]

    if not matches:
        print("No matching contact found.")
        return

    for index, contact in enumerate(matches, start=1):
        print(f"{index}. {contact['name']} - {contact['phone']}")

    try:
        choice = int(input("Select contact number: "))

        if choice < 1 or choice > len(matches):
            print("Invalid selection!")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    contact = matches[choice - 1]

    print("\nPress Enter to keep the existing value.")

    name = input(f"New name ({contact['name']}): ").strip()
    phone = input(f"New phone ({contact['phone']}): ").strip()
    email = input(f"New email ({contact['email']}): ").strip()

    if name:
        contact["name"] = name

    if phone:
        contact["phone"] = phone

    if email:
        contact["email"] = email

    save_contacts(contacts)
    print("Contact updated successfully!")


# Function 7: Delete a contact
def delete_contact(contacts):
    print("\n----- DELETE CONTACT -----")

    search_name = input("Enter name to delete: ").strip().casefold()

    matches = [
        contact for contact in contacts
        if search_name and search_name in contact["name"].casefold()
    ]

    if not matches:
        print("No matching contact found.")
        return

    for index, contact in enumerate(matches, start=1):
        print(f"{index}. {contact['name']} - {contact['phone']}")

    try:
        choice = int(input("Select contact number to delete: "))

        if choice < 1 or choice > len(matches):
            print("Invalid selection!")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    contact = matches[choice - 1]

    confirm = input(
        f"Are you sure you want to delete {contact['name']}? (yes/no): "
    ).strip().lower()

    if confirm == "yes":
        contacts.remove(contact)
        save_contacts(contacts)
        print("Contact deleted successfully!")
    else:
        print("Deletion cancelled.")


# Main program
def main():
    contacts = load_contacts()

    print("=" * 40)
    print("          CONTACT BOOK")
    print("=" * 40)

    while True:
        print("\n1. Add Contact")
        print("2. List Contacts")
        print("3. Search Contact")
        print("4. Edit Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            list_contacts(contacts)

        elif choice == "3":
            search_contact(contacts)

        elif choice == "4":
            edit_contact(contacts)

        elif choice == "5":
            delete_contact(contacts)

        elif choice == "6":
            print("\nThank you for using Contact Book!")
            break

        else:
            print("Invalid choice! Please select 1 to 6.")


# Run the program
if __name__ == "__main__":
    main()
