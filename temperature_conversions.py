def to_fahrenheit(celsius):
    return 9/5 * celsius + 32

def to_celsius(fahrenheit):
    return 5/9 * (fahrenheit - 32)



temp = float(input("Enter the temperature: "))


scale = input("Convert to (Celsius / Fahrenheit): ").strip().lower()

if scale in ["fahrenheit", "f"]:
    result = to_fahrenheit(temp)
    print(f"The temperature in Fahrenheit is {result:.2f}")

elif scale in ["celsius", "c"]:
    result = to_celsius(temp)
    print(f"The temperature in Celsius is {result:.2f}")

else:
    print("Invalid scale! Please enter 'Celsius' or 'Fahrenheit'.")
