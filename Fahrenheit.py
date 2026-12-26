

def fahr(c):
    return 9/5 * c + 32

print("Celsius   Fahrenheit")
for c in range(1, 101):
    print(f"{c:<8}  {fahr(c):.1f}")
