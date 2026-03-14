print("===== Parking Fee Calculation System =====")

vehicle_type = input("Enter vehicle type (motorcycle, car, bus): ").lower()
hours = int(input("Enter number of hours parked: "))

if vehicle_type == "motorcycle":
    if hours <= 1:
        fee = 1
    else:
        fee = 1 + (hours - 1) * 0.5

elif vehicle_type == "car":
    if hours <= 1:
        fee = 2
    else:
        fee = 2 + (hours - 1) * 1

elif vehicle_type == "bus":
    if hours <= 1:
        fee = 3
    else:
        fee = 3 + (hours - 1) * 2

else:
    fee = 0
    print("Invalid vehicle type!")

if fee > 0:
    print(f"The total parking fee for your {vehicle_type} is: ${fee}")