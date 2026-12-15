# Create a class to represent an User.
class User:
    """A simple attempt to model an user."""
    def __init__(self, first_name, last_name, age):
        """Initialize user description attributes."""
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.login_attempts = 0

    def describe_user(self):
        """Prints user information."""
        print(f"{self.first_name.title()} {self.last_name.title()} is {self.age} years old.")

    def greet_user(self):
        """Print a greeting for the user."""
        full_name = f"{self.first_name} {self.last_name}"
        print(f"Hello {full_name.title()}!")

    def count_login_atttempts(self):
        """Display the number of login attempts made by the user."""
        full_name = f"{self.first_name} {self.last_name}"
        print(f"{full_name.title()} has attempted to login {self.login_attempts} times.")

    def increment_login_attempts(self):
        """Increase the number of login attempts by 1."""
        self.login_attempts += 1

    def reset_login_attempts(self):
        """Reset the number of login attempts to 0."""
        self.login_attempts = 0

# Creating multiple instances.
user_1 = User("Andy", "Simons", 24)
user_1.describe_user()
user_1.greet_user()
print()

user_2 = User("Brad", "McCarthy", 26)
user_2.describe_user()
user_2.greet_user()
print()

user_3 = User("Claus", "Calvin", 22)
user_3.describe_user()
user_3.greet_user()
print()

# Modify and reset the login attempt attribute.
user_1.count_login_atttempts()
user_1.increment_login_attempts()
user_1.increment_login_attempts()
user_1.increment_login_attempts()
user_1.increment_login_attempts()
user_1.increment_login_attempts()
user_1.count_login_atttempts()
user_1.reset_login_attempts()
user_1.count_login_atttempts()
print()

class Privileges():
    """Represents the privileges availabel to the Admin."""
    def __init__(self):
        """Initialise the list of privileges."""
        self.privileges = ["Can add post.", "Can delete post.", "Can ban user."]

    def show_privileges(self):
        print("Admin has access to the following privileges:")
        for p in self.privileges:
            print(p)

# Creating a child class.
class Admin(User):
    """Represents 'admin' which is a special type of user."""
    def __init__(self, first_name, last_name, age):
        """Initialise the parent class attributes."""
        super().__init__(first_name, last_name, age)
        self.privilege = Privileges()

admin_1 = Admin("Dan", "Dunst", 30)
admin_1.privilege.show_privileges()