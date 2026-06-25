# Contact Book (CLI)

contacts = {}
phone_numbers = set()

while True:
    print("\n===== Contact Book =====")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Display All Contacts")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        name = input("Enter Name: ")
        number = input("Enter Phone Number: ")

        if number in phone_numbers:
            print("Duplicate phone number! Contact not added.")
        else:
            contacts[name] = number
            phone_numbers.add(number)
            print("Contact added successfully.")

    elif choice == "2":
        name = input("Enter Name to Search: ")
        if name in contacts:
            print(name, ":", contacts[name])
        else:
            print("Contact not found.")

    elif choice == "3":
        name = input("Enter Name to Update: ")
        if name in contacts:
            new_number = input("Enter New Phone Number: ")

            if new_number in phone_numbers:
                print("Phone number already exists!")
            else:
                phone_numbers.remove(contacts[name])
                contacts[name] = new_number
                phone_numbers.add(new_number)
                print("Contact updated successfully.")
        else:
            print("Contact not found.")

    elif choice == "4":
        name = input("Enter Name to Delete: ")
        if name in contacts:
            phone_numbers.remove(contacts[name])
            del contacts[name]
            print("Contact deleted successfully.")
        else:
            print("Contact not found.")

    elif choice == "5":
        if contacts:
            print("\nAll Contacts:")
            for name, number in contacts.items():
                print(name, ":", number)
        else:
            print("No contacts available.")

    elif choice == "6":
        print("Thank you for using Contact Book!")
        break

    else:
        print("Invalid choice! Please try again.")
