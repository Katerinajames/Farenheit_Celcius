
def fahr(c):
    """Convert Celsius to Fahrenheit."""
    return 9 / 5 * c + 32


print(f"{'Celsius':<10} {'Fahrenheit':<12}")
print("-" * 22)

for c in range(1, 101):
    print(f"{c:<10} {fahr(c):.1f}")
