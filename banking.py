# - InsufficientFundsError: raised when withdrawal amount exceeds balance
# - InvalidTransactionError: raised when amount is negative or zero
# 
# The function should:
# - Accept prompt, current balance, and minimum balance (for overdraft protection)
# - Validate withdrawal amount is a valid number (raise ValueError if not)
# - Check if amount is positive (raise InvalidTransactionError if not)
# - Check if withdrawal would bring balance below minimum (raise InsufficientFundsError if so)
# - Return the withdrawal amount if valid
# - Keep asking until valid input

print("=== Task 1: Bank Account Withdrawal System ===")
print("Current Balance: $1000.00")
print("Minimum Balance: $100.00\n")

def process_withdrawal(prompt, balance, min_balance):
    should_execute = True
    #
    # Write your code here.
    # Define InsufficientFundsError class
    # Define InvalidTransactionError class
    # Validate withdrawal rules
    # Handle all exceptions with appropriate messages
    #

    def my_decorator(cls):
        return type(cls.__name__,(Exception,),dict(cls.__dict__))
    @my_decorator
    class InsufficientFundsError:
        pass
    @my_decorator
    class InvalidTransactionError:
        pass
    while should_execute:
        try:
            amount_str = input(prompt)
            amount = float(amount_str)
            if amount <= 0:
                raise InvalidTransactionError("Invalid Transaction. Amount must be greater than $0")
            elif (balance - amount) < min_balance:
                raise InsufficientFundsError(f"Insufficient funds. Avalaible balance is {balance} and minimum balance is {min_balance}")

            else:
                return amount
        except ValueError:
            print("Amount must be numbers")
        except InvalidTransactionError as m:
            print(f"Error: {m}")
        except InsufficientFundsError as m:
            print(f"Error: {m}")

amount = process_withdrawal("Enter withdrawal amount: ", 1000.00, 100.00)
print(f"Withdrawal successful: ${amount}")
print(f"New balance: ${1000.00 - float(amount)}")
print()

