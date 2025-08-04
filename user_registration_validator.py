# user_registration_validator.py
# This script provides a user registration utility that allows users to register with a username and role.
# It includes functionality to add users, list users, filter by role, and sort users by username.
# It also includes error handling for invalid user roles and duplicate entries.
# Adding an option to save and load users from a file is not included in this version.
import json

def save_users_to_file(users, filename='users.json'): # This function saves the users list to a JSON file
    try:
        with open(filename, 'w') as file:
            json.dump(users, file, indent=4)  # Save users to a JSON file
    except Exception as e:
        print(f"Error saving users to file: {e}")
    else:
        print(f"Users saved to {filename}.")
def load_users_from_file(filename='users.json'): # This function loads users from a JSON file
    try:
        with open(filename, 'r') as file:
            return json.load(file)
    except FileNotFoundError: # Handle the case where the file does not exist and return an empty list
        print(f"File {filename} not found. Starting with an empty user list.")
        return []
    except Exception as e: # Handle any other exceptions that may occur during file operations
        print(f"Unexpected error loading users: {e}")
        return []
    except json.JSONDecodeError: # Handle JSON decoding errors
        print(f"Error decoding JSON from file {filename}. Starting with an empty user list.")
        return []
users = load_users_from_file()  # Initialize an empty list to store user data

# Load existing users from file at the start
# Custom exception for invalid user roles
class InvalidUserRoleError(Exception):
    def __init__(self, role):
        super().__init__(f"Invalid user role: {role}. Allowed roles are 'admin', 'user', or 'moderator'.")

def add_user(users):
    username = input("Enter username: ").strip().lower() # Normalize username to lowercase and strip whitespace
    role = input("Enter role (admin/user/moderator): ").strip().lower() # Normalize role to lowercase and strip whitespace
    valid_roles = {'admin', 'user', 'moderator'}
    try:
        if role not in valid_roles:
            raise InvalidUserRoleError(role) # Raise custom exception if role is invalid
    except InvalidUserRoleError as e:
        print(e)
        return add_user(users) # Prompt user to try again if role is invalid
    # Check for duplicate username and role
    if any(u['username'] == username and u['role'] == role for u in users):
        print(f"User '{username}' with role '{role}' already exists. Duplicate not added.")
        return  # Return to main menu
    user = {"username": username, "role": role}
    users.append(user)
    save_users_to_file(users)  # Save users to file after adding a new user
    print(f"User '{username}' with role '{role}' added successfully.")
    # Ask if the user wants to add another user
    print("Do you want to add another user? (yes/no)")
    while True:
        another = input().strip().lower()
        if another not in ['yes', 'no']:
            print("Invalid input. Please enter 'yes' or 'no'.") # if the input is not 'yes' or 'no', prompt the user again
            continue
        break
    if another == 'yes':
        return add_user(users)
    else:
        print("Returning to main menu.")
        return  # Return to main menu
def filter_by_role(users): # This function filters users by their role
    role = input("Enter role to filter by (admin/user/moderator): ").strip().lower()
    if role not in ['admin', 'user', 'moderator']:
        print(f"Invalid role: {role}. Allowed roles are 'admin', 'user', or 'moderator'.")
        return
    filtered_users = [user for user in users if user['role'] == role]
    if not filtered_users:
        print(f"No users found with role '{role}'.")
    else:
        print(f"Users with role '{role}':")
        for user in filtered_users:
            print(f"Username: {user['username']}")
    return
def list_users(users): # This function lists all registered users
    if not users:
        print("No users registered.")
    else:
        print("Registered users:")
    for user in users:
        print(f"Username: {user['username']}, Role: {user['role']}")
    return
def sort_by_username(users): # This function sorts users by their username
    if not users:
        print("No users registered to sort.")
        return 
    sorted_users = sorted(users, key=lambda x: x['username'])
    print("Users sorted by username:")
    for user in sorted_users:
        print(f"Username: {user['username']}, Role: {user['role']}")
    return


def remove_user_from_file(users, filename='users.json'):
    print("Current registered users:")
    list_users(users)  # List current users before removal
    print("Enter the username of the user you want to remove:")
    username = input().strip().lower()  # Normalize username to lowercase and strip whitespace
    role = input("Enter the role of the user to remove (admin/user/moderator): ").strip().lower()  # Normalize role to lowercase and strip whitespace
    if not any(user['username'] == username and user['role'] == role for user in users): # Check if the user exists
        users = [user for user in users if not (user['username'] == username and user['role'] == role)] # Filter out the user to be removed
        print(f"User '{username}' with role '{role}' not found.") # If the user does not exist, print a message and do not modify the file
        return

    users[:] = [user for user in users if not (user['username'] == username and user['role'] == role)]  # Remove the user from the list
    try:
        with open(filename, 'w') as file: # Open the file in write mode and remove the exact user/role combo
            json.dump(users, file, indent=4)
            print(f"User '{username}' with role '{role}' removed successfully.")
    except FileNotFoundError:
        print(f"File {filename} not found. Cannot remove user.")
    except json.JSONDecodeError:
        print(f"Error decoding JSON from file {filename}. Cannot remove user.")
    except Exception as e:
        print(f"Error removing users from file: {e}")


def user_registration_validator():
    global users  # Use the global users list to access it across functions
    print("Welcome to the User Registration Utility!")
    while True:
        print("\nMain Menu:")
        print("1. Add user")
        print("2. List users")
        print("3. Filter by role")
        print("4. Sort by username")
        print("5. Remove user")
        print("6. Exit")

        choice = input("Choose an option (1-6): ")

        if choice == '1':
            add_user(users)
        elif choice == '2':
            list_users(users)
        elif choice == '3':
            filter_by_role(users)
        elif choice == '4':
            sort_by_username(users)
        elif choice == '5':
            remove_user_from_file(users)
        elif choice == '6':
            print("Exiting program.")
            break
        else:
            print("Invalid option, please try again.")

user_registration_validator()
# This function serves as the main entry point for the user registration utility.
# It displays a menu for the user to choose actions such as adding users, listing users,
# filtering by role, sorting by username, or exiting the program.
# It uses a while loop to keep the program running until the user chooses to exit.
