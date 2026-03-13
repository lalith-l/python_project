import csv
import os

def contact_book():
    filename = "contacts.csv"
    
    while True:
        print("\n=== Contact Book ===")
        print("1. View all contacts")
        print("2. Add new contact")
        print("3. Search contacts")
        print("4. Update contact")
        print("5. Delete contact")
        print("6. Export to text file")
        print("7. Back to main menu")
        
        choice = input("\nChoose option (1-7): ").strip()
        
        if choice == '1':
            view_contacts(filename)
        elif choice == '2':
            add_contact(filename)
        elif choice == '3':
            search_contacts(filename)
        elif choice == '4':
            update_contact(filename)
        elif choice == '5':
            delete_contact(filename)
        elif choice == '6':
            export_contacts_txt(filename)
        elif choice == '7':
            break
        else:
            print("Invalid option")

def load_contacts(filename):
    contacts = []
    if os.path.exists(filename):
        try:
            with open(filename, 'r', newline='') as file:
                reader = csv.DictReader(file)
                contacts = list(reader)
        except:
            print("Error reading contacts file")
    return contacts

def save_contacts(contacts, filename):
    fieldnames = ['name', 'phone', 'email', 'address']
    try:
        with open(filename, 'w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(contacts)
        return True
    except:
        print("Error saving contacts")
        return False

def view_contacts(filename):
    contacts = load_contacts(filename)
    
    if not contacts:
        print("\nNo contacts found!")
        return
    
    print(f"\n=== All Contacts ({len(contacts)}) ===")
    for i, contact in enumerate(contacts, 1):
        print(f"\n{i}. {contact['name']}")
        print(f"   Phone: {contact['phone']}")
        print(f"   Email: {contact['email']}")
        print(f"   Address: {contact['address']}")

def add_contact(filename):
    print("\n--- Add New Contact ---")
    
    name = input("Name: ").strip()
    if not name:
        print("Name cannot be empty!")
        return
    
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()
    address = input("Address: ").strip()
    
    contacts = load_contacts(filename)
    
    new_contact = {
        'name': name,
        'phone': phone,
        'email': email,
        'address': address
    }
    
    contacts.append(new_contact)
    
    if save_contacts(contacts, filename):
        print(f"Contact '{name}' added successfully!")

def search_contacts(filename):
    search_term = input("\nEnter search term (name/phone/email): ").strip().lower()
    if not search_term:
        return
    
    contacts = load_contacts(filename)
    matches = []
    
    for contact in contacts:
        if (search_term in contact['name'].lower() or
            search_term in contact['phone'] or
            search_term in contact['email'].lower()):
            matches.append(contact)
    
    if matches:
        print(f"\n=== Found {len(matches)} match(es) ===")
        for i, contact in enumerate(matches, 1):
            print(f"\n{i}. {contact['name']}")
            print(f"   Phone: {contact['phone']}")
            print(f"   Email: {contact['email']}")
            print(f"   Address: {contact['address']}")
    else:
        print("No matches found!")

def update_contact(filename):
    contacts = load_contacts(filename)
    if not contacts:
        print("No contacts to update!")
        return
    
    view_contacts(filename)
    
    try:
        index = int(input(f"\nEnter contact number to update (1-{len(contacts)}): ")) - 1
        if index < 0 or index >= len(contacts):
            print("Invalid contact number!")
            return
    except ValueError:
        print("Please enter a valid number!")
        return
    
    contact = contacts[index]
    print(f"\nUpdating: {contact['name']}")
    print("(Press Enter to keep current value)")
    
    name = input(f"Name [{contact['name']}]: ").strip()
    phone = input(f"Phone [{contact['phone']}]: ").strip()
    email = input(f"Email [{contact['email']}]: ").strip()
    address = input(f"Address [{contact['address']}]: ").strip()
    
    # Update only if new value provided
    if name:
        contact['name'] = name
    if phone:
        contact['phone'] = phone
    if email:
        contact['email'] = email
    if address:
        contact['address'] = address
    
    if save_contacts(contacts, filename):
        print("Contact updated successfully!")

def delete_contact(filename):
    contacts = load_contacts(filename)
    if not contacts:
        print("No contacts to delete!")
        return
    
    view_contacts(filename)
    
    try:
        index = int(input(f"\nEnter contact number to delete (1-{len(contacts)}): ")) - 1
        if index < 0 or index >= len(contacts):
            print("Invalid contact number!")
            return
    except ValueError:
        print("Please enter a valid number!")
        return
    
    contact = contacts[index]
    confirm = input(f"Delete '{contact['name']}'? (y/n): ").lower()
    
    if confirm.startswith('y'):
        removed = contacts.pop(index)
        if save_contacts(contacts, filename):
            print(f"Contact '{removed['name']}' deleted!")

def export_contacts_txt(filename):
    contacts = load_contacts(filename)
    if not contacts:
        print("No contacts to export!")
        return
    
    txt_filename = "contacts_export.txt"
    try:
        with open(txt_filename, 'w') as f:
            f.write("CONTACT BOOK EXPORT\n")
            f.write("=" * 50 + "\n\n")
            
            for i, contact in enumerate(contacts, 1):
                f.write(f"{i}. {contact['name']}\n")
                f.write(f"   Phone: {contact['phone']}\n")
                f.write(f"   Email: {contact['email']}\n")
                f.write(f"   Address: {contact['address']}\n\n")
        
        print(f"Contacts exported to {txt_filename}")
    except:
        print("Error exporting contacts!")
       # Add this at the very end of the contact book code
if __name__ == "__main__":
    contact_book()