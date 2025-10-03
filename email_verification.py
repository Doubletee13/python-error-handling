import re

# ===== TASK 2: Email Validator =====
# Create a custom InvalidEmailError exception
# The function should validate email format and raise InvalidEmailError if:
# - Email doesn't contain exactly one '@' symbol
# - Email doesn't contain at least one '.' after the '@'
# If input is empty, raise ValueError with message "Error: email cannot be empty"
# Keep asking until a valid email is entered

print("=== Task 2: Email Validator ===")
print("Email must contain '@' and a domain with '.'\n")

def validate_email(prompt):
    #
    # Write your code here.
    # Define InvalidEmailError class
    # Validate email format
    # Handle exceptions and keep prompting
    #
    should_execute = True
    def my_decorator(cls):
        return type(cls.__name__,(Exception,),dict(cls.__dict__))
    @my_decorator
    class InvalidEmailError:
        pass
    while should_execute:
        try:
            email = input(prompt)
            if email == "":
                raise ValueError
            '''
            if "@" not in email:
                raise InvalidEmailError("Must include @")
            if "@" in email:
                val = email.index("@")
                new_email = email[val:]
                if "." not in new_email:
                    raise InvalidEmailError("Must include .")
            '''
            if not re.match(r"^[^@]+@[^@]+\.[^@]+$",email):
                raise InvalidEmailError("Email must contain '@' and a '.' after the '@'")
            return email
        except ValueError:
            print("Error: email cannot be empty")
        except InvalidEmailError as m:
            print("Error:",m)
        #except InvalidEmailError as m:
            #print("Error",m)

email = validate_email("Enter your email: ")
print(f"Email accepted: {email}")
print()
