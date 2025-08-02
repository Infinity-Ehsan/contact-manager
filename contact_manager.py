import json

def save_contacts_to_file(contacts, filename="contacts.json"):
    with open(filename, "w") as f:
        json.dump(contacts, f, indent=4)

def load_contacts_from_file(filename="contacts.json"):
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

contacts = load_contacts_from_file()


def show_menu():
    print("====== Contact Manager ======")
    print("1. Add new contact")
    print("2. Show all contacts")
    print("3. Edit contact")
    print("4. Delete contact")
    print("5. Search contact")
    print("\033[91m6. Exit\033[0m")
    print("\033[91m=\033[0m"*29)
    print("Enter your choice(1-6): ")
    
##########
def get_menu_choice(max_tries=3):
    invalid_count = 0
    while True:
        show_menu()
        choice = input().strip()
        if choice in {"1", "2", "3", "4", "5", "6"}:
            return choice
        else:
            invalid_count += 1
            print("❌ Invalid choice. Please enter 1, 2, 3, 4, 5 or 6.")
            if invalid_count >= max_tries:
                print("🚫 Too many invalid attempts. Exiting.")
                return "exit"

##########
def get_valid_input(prompt, input_type="str", max_tries=None):
    tries = 0
    while True:
        value = input(prompt).strip()

        if input_type == "int":
            if value.isdigit():
                return value
            else:
                print("❌ Please enter only digits.")
        elif input_type == "phone":
            if value.isdigit() and len(value) == 11 and value.startswith("09"):
                return value
            else:
                print("❌ Invalid phone number.")
        elif input_type == "email":
            if "@" in value and "." in value:
                return value
            else:
                print("❌ Invalid email format.")
        else:
            if value:
                return value
            else:
                print("❌ Input cannot be empty.")

        tries += 1
        if max_tries is not None and tries >= max_tries:
            print("🚫 Too many invalid attempts.")
            return None


##########
def is_duplicate(contacts, key, value, exclude_contact=None):
    for contact in contacts:
        if exclude_contact is not None and contact == exclude_contact:
            continue
        if contact[key].lower() == value.lower():
            return True
    return False


##########
def add_contact(contacts):
    while True:
        name = get_valid_input("Enter Name: ")
        if is_duplicate(contacts, "name", name):
            print("🔂 This name already exists.")
            continue

        phone = get_valid_input("Enter Phone Number: ", input_type="phone", max_tries=3)
        if phone is None:
            print("❌ Too many invalid attempts. Returning to menu...")
            return
        if is_duplicate(contacts, "phone", phone):
            print("🔂 This phone number already exists.")
            continue

        email = get_valid_input("Enter Email: ", input_type="email")
        if is_duplicate(contacts, "email", email):
            print("🔂 This email already exists.")
            continue

        city = get_valid_input("Enter City: ")

        contact = {
            "name": name,
            "phone": phone,
            "email": email,
            "city": city
        }
        contacts.append(contact)
        save_contacts_to_file(contacts)  
        print(f"✅ Contact for {name} added successfully.")

        while True:
            add_more = input("Do you want to add another contact (yes/no)? ").strip().lower()
            if add_more in ["yes", "no"]:
                break
            else:
                print("Please enter 'yes' or 'no'.")

        if add_more != "yes":
            break


##########            
def show_contact(contacts):
    if not contacts:
        print("📭 No contacts found.")
        return
    for i, contact in enumerate(sorted(contacts, key=lambda x: x["name"].lower()), 1):
        print(f"""
🆔 Contact #{i}
{"Name: ".ljust(12)}{contact['name'].ljust(12)}
{"Phone: ".ljust(12)}{contact['phone'].ljust(12)}
{"Email : ".ljust(12)}{contact['email'].ljust(12)}
{"City : ".ljust(12)}{contact['city'].ljust(12)}
""")


##########
def edit_contact(contacts):
    if not contacts:
        print("📭 No contacts available to edit.")
        return

    search_name = input("Enter the name of the contact to edit: ").strip().lower()
    found = False

    for contact in contacts:
        if contact["name"].lower() == search_name:
            found = True
            print("🔍 Contact found. Leave input empty to keep current value.")
            
            new_name = input(f"New name [{contact['name']}]: ").strip()
            if new_name:
                if is_duplicate(contacts, "name", new_name, exclude_contact=contact):
                    print("🔂 This name already exists. Keeping old one.")
                else:
                    contact["name"] = new_name

            new_phone = input(f"New phone [{contact['phone']}]: ").strip()
            if new_phone:
                if new_phone.isdigit() and len(new_phone) == 11 and new_phone.startswith("09"):
                    if is_duplicate(contacts, "phone", new_phone, exclude_contact=contact):
                        print("🔂 This phone number already exists. Keeping old one.")
                    else:
                        contact["phone"] = new_phone
                else:
                    print("❌ Invalid phone. Keeping the old one.")

            new_email = input(f"New email [{contact['email']}]: ").strip()
            if new_email:
                if "@" in new_email and "." in new_email:
                    if is_duplicate(contacts, "email", new_email, exclude_contact=contact):
                        print("🔂 This email already exists. Keeping old one.")
                    else:
                        contact["email"] = new_email
                else:
                    print("❌ Invalid email. Keeping the old one.")

            new_city = input(f"New city [{contact['city']}]: ").strip()
            if new_city:
                contact["city"] = new_city
            
            save_contacts_to_file(contacts)
            print("✅ Contact updated successfully.")
            break

    if not found:
        print("❌ Contact not found.")
        

##########
def delete_contact(contacts):
    if not contacts:
        print("📭 No contacts available to delete.")
        return

    print("🗑️ Delete by:")
    print("1. Name")
    print("2. Phone")
    print("3. Email")
    choice = input("Choose an option (1-3): ").strip()

    if choice not in {"1", "2", "3"}:
        print("❌ Invalid option. Returning to menu.")
        return

    key_map = {"1": "name", "2": "phone", "3": "email"}
    key = key_map[choice]
    search_value = input(f"Enter the {key} to delete: ").strip().lower()

    found = False
    for contact in contacts:
        if contact[key].lower() == search_value:
            found = True
            print("🔍 Contact found:")
            print(f"{'Name':<10}: {contact['name']}")
            print(f"{'Phone':<10}: {contact['phone']}")
            print(f"{'Email':<10}: {contact['email']}")
            print(f"{'City':<10}: {contact['city']}")

            confirm = input("Type 'delete' to confirm deletion: ").strip().lower()
            if confirm == "delete":
                contacts.remove(contact)
                save_contacts_to_file(contacts)
                print("🗑️ Contact deleted successfully.")
            else:
                print("❌ Deletion cancelled.")
            break

    if not found:
        print("❌ Contact not found.")


##########
def search_contact(contacts):
    if not contacts:
        print("📭 No contacts to search.")
        return

    search_value = input("Enter search term (name, phone, or email): ").strip().lower()
    if not search_value:
        print("Showing all contacts:")
        show_contact(contacts)
        return

    found_contacts = [c for c in contacts if
                      search_value in c["name"].lower() or
                      search_value in c["phone"].lower() or
                      search_value in c["email"].lower()]

    if not found_contacts:
        print(f"❌ No contacts found matching '{search_value}'.")
    else:
        print(f"✅ Found {len(found_contacts)} contact(s):")
        show_contact(found_contacts)

##########

        
while True:
    number = get_menu_choice()
    
    if number in {"6", "exit"}:
        save_contacts_to_file(contacts)
        print("✅ Contacts saved. Bye!")
        break
    elif number == "1":
        add_contact(contacts)
    elif number == "2":
        show_contact(contacts)
    elif number == "3":
        edit_contact(contacts)
    elif number == "4":
        delete_contact(contacts)
    elif number == "5":
        search_contact(contacts)
        