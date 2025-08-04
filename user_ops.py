import exceptions
import file_io
def add_user(users):
    valid_roles = {'admin', 'user', 'moderator'}

    while True:
        username = input("Enter username: ").strip().lower() #
        role = input("Enter role (admin/user/moderator): ").strip().lower() 
        try:
            if role not in valid_roles:
                raise exceptions.InvalidUserRoleError(role)  # Raise custom exception if role is invalid
        except exceptions.InvalidUserRoleError as e:
            print(e)
            continue  # Prompt user to try again if role is invalid

        if any(u['username'] == username and u['role'] == role for u in users):
            print(f"User '{username}' with role '{role}' already exists. Duplicate not added.")
        else:
            user = {"username": username, "role": role}
            users.append(user)
            file_io.save_users_to_file(users)
            print(f"User '{username}' with role '{role}' added successfully.")

        # Ask to add another user
        while True:
            another = input("Do you want to add another user? (yes/no): ").strip().lower()
            if another in ['yes', 'no']:
                break
            print("Invalid input. Please enter 'yes' or 'no'.")

        if another == 'no':
            print("Returning to main menu.")
            break
        else:
            return add_user(users)
        # if 'yes', loop continues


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




