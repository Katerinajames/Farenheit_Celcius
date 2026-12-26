
# Celsius to Fahrenheit Converter

A simple Python program that converts temperatures from Celsius to Fahrenheit for values ranging from 1°C to 100°C.

## Formula

The conversion uses the standard formula:

\[
F = \frac{9}{5} \times C + 32
\]

## How to Run

1. Make sure you have Python 3 installed.
2. Save the code in a file named `celsius_to_fahrenheit.py`.
3. Run it with:

```bash
python celsius_to_fahrenheit.py


Example Output

Celsius   Fahrenheit
1         33.8
2         35.6
3         37.4
...
100       212.0

Notes

    The program prints temperatures from 1°C to 100°C.
    Fahrenheit values are displayed with one decimal place.





    



# Temperature Converter (Celsius ↔ Fahrenheit)**

A simple Python program that converts temperatures between Celsius and Fahrenheit.

## Features

- Convert from Celsius to Fahrenheit
- Convert from Fahrenheit to Celsius
- Accepts both full words (`Celsius`, `Fahrenheit`) and short forms (`c`, `f`)
- Case-insensitive input
- Error handling for invalid scale

## Formula

- **Celsius to Fahrenheit:** 
\( F = \dfrac{9}{5} \times C + 32 \)

- **Fahrenheit to Celsius:**  
  \( C = \dfrac{5}{9} \times (F - 32) \)

## How to Run

1. Make sure you have **Python 3** installed.
2. Save the code in a file named `temperature_converter.py`.
3. Run the program:

```bash
python temperature_converter.py

Example Usage

Enter the temperature: 25
Convert to (Celsius / Fahrenheit): Fahrenheit
The temperature in Fahrenheit is 77.00

Enter the temperature: 77
Convert to (Celsius / Fahrenheit): c
The temperature in Celsius is 25.00

Code
python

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

Notes

    The program asks for a temperature value and the target scale.
    Results are displayed with two decimal places.






