print("===== Electricity Bill Calculator =====")

usage = float(input("Enter electricity usage in kWh: "))

if usage <= 100:
    total_bill = usage * 0.10
elif usage <= 300:
    total_bill = usage * 0.15
else:
    total_bill = usage * 0.20

print(f"Total cost for {usage} kWh is: ${total_bill:.2f}")