import user_ops # Import user_ops to handle user operations
import file_io # Import file_io to handle file operations
users = file_io.load_users_from_file()  # Initialize an empty list to store user data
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
            user_ops.add_user(users)
        elif choice == '2':
            user_ops.list_users(users)
        elif choice == '3':
            user_ops.filter_by_role(users)
        elif choice == '4':
            user_ops.sort_by_username(users)
        elif choice == '5':
            file_io.remove_user_from_file(users)
        elif choice == '6':
            print("Exiting program.")
            break
        else:
            print("Invalid option, please try again.")
user_registration_validator()  # Start the user registration validator