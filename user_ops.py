import exceptions
import file_io
def add_user(users):
    username = input("Enter username: ").strip().lower() # Normalize username to lowercase and strip whitespace
    role = input("Enter role (admin/user/moderator): ").strip().lower() # Normalize role to lowercase and strip whitespace
    valid_roles = {'admin', 'user', 'moderator'}
    try:
        if role not in valid_roles:
            raise exceptions.InvalidUserRoleError(role) # Raise custom exception if role is invalid
    except exceptions.InvalidUserRoleError as e:
        print(e)
        return add_user(users) # Prompt user to try again if role is invalid
    # Check for duplicate username and role
    if any(u['username'] == username and u['role'] == role for u in users):
        print(f"User '{username}' with role '{role}' already exists. Duplicate not added.")
        return  # Return to main menu
    user = {"username": username, "role": role}
    users.append(user)
    file_io.save_users_to_file(users)  # Save users to file after adding a new user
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




