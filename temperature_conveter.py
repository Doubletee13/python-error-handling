# ===== TASK 3: Temperature Converter =====
# Create a custom TemperatureError exception
# The function should convert Celsius to Fahrenheit and raise TemperatureError if:
# - Temperature is below absolute zero (-273.15°C)
# - Temperature is above the surface of the sun (5500°C)
# If input is not a number, raise ValueError with message "Error: invalid temperature"
# Keep asking until a valid temperature is entered

print("=== Task 3: Temperature Converter ===")
print("Enter temperature in Celsius (must be between -273.15°C and 5500°C)\n")

def convert_temperature(prompt):
    #
    # Write your code here.
    # Define TemperatureError class
    # Convert input to float
    # Validate temperature range
    # Calculate Fahrenheit: (celsius * 9/5) + 32
    # Handle exceptions and keep prompting
    #
    should_execute = True
    def my_decorator(cls):
        return type(cls.__name__,(Exception,),dict(cls.__dict__))
    @my_decorator
    class TemperatureError:
        pass
    while should_execute:
        try:
            temp_str = input(prompt)
            temp = float(temp_str)
            if temp < -273.15 or temp > 5500:
                raise TemperatureError("Temperature must be between the range of -273.15 to 5500")
            return temp
        except ValueError:
            print("Error: invalid temperature")
        except TemperatureError as m:
            print("Error:",m)

celsius = convert_temperature("Enter temperature in Celsius: ")
fahrenheit = (float(celsius) * 9/5) + 32
print(f"{celsius}°C = {fahrenheit}°F")
print()
