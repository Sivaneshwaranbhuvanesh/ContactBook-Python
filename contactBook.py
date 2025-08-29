#contact app
contacts = []

def addContact(user_inut):
    contacts.append(user_inut)
    return

def viewContacts():
    for contact in contacts:
        if contact:
            print(contact)
    print("no contacts")
    return

def updateContact():
    updateContact = input("Enter the contact name to update: ").strip()
    for contact in contacts:
        if contact["name"].lower() == updateContact.lower():
            newName = input("Enter the name to update(leave blank if you don't want to update: )").strip()
            newNumber = input("Enter the name to update(leave blank if you don't want to update: )").strip()
            newemail = input("Enter the name to update(leave blank if you don't want to update: )").strip()

            if newName:
                contact["name"] = newName
            if newNumber:
                contact["Phone_number"] = newNumber
            if newemail:
                contact["email"] = newemail
            print("contact updated successfully!!")
            return
    print("contact not found")


def deleteContact():
    Name = input("Enter name to delete: ").strip()
    for i,contact in enumerate(contacts):
        if contact["name"].lower() == Name.lower():
            res = contacts.pop(i)
            print("contact removed ",res)
            return
    print("contact not found")

def searchContact():
    option = input("1.searchByName\n2.searchByPhoneNumber\n")
    if option == "1":
        searchName = input("Enter the Name to Search: ").strip()
        founded = False
        for contact in contacts:
            if contact["name"].lower() == searchName.lower():
                print("Contact founded: ",contact)
                founded = True
        if(not founded):
           print("not found the contact")


    elif option == "2":
        searchPhone = input("Enter the Name to Search: ").strip()
        founded = False
        for contact in contacts:
            if contact["Phone_number"].lower() == searchPhone.lower():
                print("Contact founded: ",contact)
                founded = True
        if(not founded):
           print("not found the contact")
    return

while True:
    user = input("1.addContacts\n2.viewContacts\n3.searchContacts\n4.updateContact\n5.deleteContact\n6.exit\n")
    if user == "1":
        name = input("Enter Name: ").strip()
        phone_number = input("Enter the mobileNumber: ")
        email = input("\nEnter the Email: ")
        addContact({"name":name,"Phone_number":phone_number,"email":email})
    
    elif user == "2":
        viewContacts()

    elif user == "3":
        searchContact()

    elif user == "4":
        updateContact()

    elif user == "5":
        deleteContact()

    elif user == "6":
        print("Goodbye")
        break
