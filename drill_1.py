name = input("Enter your Character Name: ")
magic = int(input("Base Magic: "))
strength = int(input("Base Strength: "))

power = (magic * strength) + 1000

print(f"Welcome, {name}! Your total power level is {power}.")

if power > 10000:
    print("Warning: Character is too overpowered for this realm.")
else:
    print("Stats registered.")
