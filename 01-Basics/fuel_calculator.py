distance = float(input("Enter the distance traveled (km): "))
fuel = float(input("Enter the fuel consumed (liters): "))

consumption = (fuel / distance) * 100

print("Average fuel consumption per 100 km:", consumption, "liters")
