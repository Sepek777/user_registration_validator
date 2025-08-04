class InvalidUserRoleError(Exception):
    def __init__(self, role):
        super().__init__(f"Invalid user role: {role}. Allowed roles are 'admin', 'user', or 'moderator'.")
