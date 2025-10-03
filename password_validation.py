# ===== TASK 1: Password Validator =====
# Create a custom WeakPasswordError exception
# The function should validate password strength and raise WeakPasswordError if:
# - Password is less than 8 characters
# - Password doesn't contain at least one digit
# If input is empty, raise ValueError with message "Error: password cannot be empty"
# Keep asking until a valid password is entered

print("=== Task 1: Password Validator ===")
print("Password must be at least 8 characters and contain at least one digit\n")

def validate_password(prompt):
    #
    # Write your code here.
    # Define WeakPasswordError class
    # Validate password rules
    # Handle exceptions and keep prompting
    #
    should_execute = True
    def my_decorator(cls):
        return type(cls.__name__,(Exception,),dict(cls.__dict__))
    @my_decorator
    class WeakPasswordError:
        pass
    while should_execute:
        try:
            password = input(prompt)
            if password == "":
                raise ValueError
            if len(password) < 8:
                raise WeakPasswordError("Password must be 8 or more characters")
            if not any(char.isdigit() for char in password):
                raise WeakPasswordError("Password must contain atleast 1 digit")
            return password
        except ValueError:
            print("Error: password cannot be empty")
        except WeakPasswordError as m:
            print("Error",m)
        except WeakPasswordError as m:
            print("Error",m)
        

password = validate_password("Enter your password: ")
print(f"Password accepted: {'*' * len(password)}")
print()
