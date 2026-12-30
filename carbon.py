# kg of CO2 per unit (rough estimates)
ELECTRICITY = 0.71   # per kWh (unit)
PETROL = 2.3         # per litre
LPG_CYLINDER = 42    # per 14.2 kg cylinder

def ask(question):
    while True:
        try:
            value = float(input(question))
            if value >= 0:
                return value
        except ValueError:
            pass
        print("Please enter a number, 0 or more.")

units = ask("Home electricity units per month: ")
cylinders = ask("LPG cylinders per month (e.g. 1 or 0.5): ")
people = ask("People in your home: ")
petrol = ask("Your own petrol use per month (litres): ")

people = max(people, 1)

results = {
    "Electricity": units * ELECTRICITY / people,
    "Cooking gas": cylinders * LPG_CYLINDER / people,
    "Petrol": petrol * PETROL,
}

total = sum(results.values())

print("\nYour monthly carbon footprint")
for name, kg in results.items():
    print(f"{name}: {kg:.1f} kg CO2")

print(f"Total: {total:.1f} kg CO2")
print(f"Per year: {total * 12 / 1000:.2f} tonnes CO2")


biggest = max(results, key=results.get)
print("\nBiggest source:", biggest)

if biggest == "Petrol":
    print("Tip: Walk, cycle or share a ride for short trips.")
elif biggest == "Cooking gas":
    print("Tip: Walk, cycle or share a ride for short trips.")
else:
    print("Tip: Walk, cycle or share a ride for short trips.")
