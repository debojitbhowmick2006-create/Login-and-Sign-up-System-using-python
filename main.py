from ops import data, save_data
def login(username):
    if username in data:
        print("Username already taken")
    else:
        password = input("Enter password: ")
        data[username] = {"password" : password}
        save_data()
        print("Logged in")

def signin(username):
    if username not in data:
        print("Username not found")
    else:
        password = input("Enter your password: ")
        if data[username]["password"] == password:
            print("Signed in")
        else:
            print("Wrong password")

def delacc(username):
    if username not in data:
        print("Username not found")
    else:
        password = input("Verify your password: ")
        if data[username]["password"] == password:
            del data[username]
            save_data()
            print("Account deleted")
        else:
            print("Wrong password")

if __name__ == "__main__":
    print("\n1 for login \n2 for signin \n3 for deleting account")
    choice = input("Enter your choice: ")
    if choice in {'1','2','3'}:
        username = input("Enter your username: ")
        if choice == '1':
            login(username)
        elif choice == '2':
            signin(username)
        else:
            delacc(username)
    else:
        print("Invalid choice")