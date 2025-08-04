import json
import user_ops
def save_users_to_file(users, filename='users.json'): # This function saves the users list to a JSON file
    try:
        with open(filename, 'w') as file:
            json.dump(users, file, indent=4)  # Save users to a JSON file
    except Exception as e:
        print(f"Error saving users to file: {e}")
    else:
        print(f"User saved to {filename}.")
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
def remove_user_from_file(users, filename='users.json'):
    print("Current registered users:")
    user_ops.list_users(users)  # List current users before removal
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