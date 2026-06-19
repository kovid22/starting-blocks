hunt_inventory = []

for i in range(3):
    hunt_inventory.append(input("Enter the loot you currently found: "))

print("Treasure Hunt Complete! Here is your final loot - ")

for item in hunt_inventory:
    print(f"- {item}")
