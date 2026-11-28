unit_price = 40
user_units = int(input("Please enter your units: "))

if user_units > 500:
    total_charges = unit_price * user_units + 1000
else:
    total_charges = unit_price * user_units

print(f"{total_charges:,}")