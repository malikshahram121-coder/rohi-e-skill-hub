print("Service Order System")
print()

# service: (name, base price for first hour, price per additional hour)
services = {
    1: ("AC Service", 1000, 800),
    2: ("Carpenter", 1200, 800),
    3: ("Electrician", 1500, 900),
}

# ---------- Customer details ----------
name = input("Name ? ").strip()
area = input("Area ? ").strip()

# Phone: remove dashes and spaces, must be 11 digits
while True:
    phone = input("Phone? ").replace("-", "").replace(" ", "")
    if phone.isdigit() and len(phone) == 11:
        break
    print("Invalid phone number. It must be exactly 11 digits.")

# Hours: must be a positive whole number
while True:
    try:
        hours = int(input("Hours ? "))
        if hours >= 1:
            break
    except ValueError:
        pass
    print("Please enter a valid number of hours (1 or more).")

# ---------- Service menu ----------
print()
for num, (title, base, extra) in services.items():
    print(f"{num}. {title} {base}, Additional Hours {extra}")

while True:
    try:
        choice = int(input("Select service (1-3): "))
        if choice in services:
            break
    except ValueError:
        pass
    print("Invalid choice. Enter 1, 2 or 3.")

# ---------- Bill calculation ----------
title, base, extra = services[choice]
total = base + (hours - 1) * extra

# ---------- Output ----------
print()
print("=" * 40)
print(f"Thankyou for Order {name}")
print(f"Our Representative will arrive to {area}")
print(f"your contact no is {phone}")
print(f"Your total Bill payable is : {total:,}")
print("=" * 40)
